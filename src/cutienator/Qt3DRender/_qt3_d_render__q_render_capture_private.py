"""
Qt3DRender::QRenderCapturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderCapturePrivate to be private: it declares the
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

  from ..QtGui import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderCapturePrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderCapturePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderCapturePrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QRenderCapturePrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderCapturePrivate that has a ritual
  and that Python can call so far, 5 names in all: 'createReply',
  'takeReply', 'setImage', 'replyDestroyed', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderCapturePrivate that Python can read are attributes, 2 in
  all: 'm_waitingReplies', 'm_pendingRequests'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QRenderCapturePrivate::~QRenderCapturePrivate()': the
    destructor: Python never removes a C++ Qt3DRender::QRenderCapturePrivate.
  - Qt's 'const QRenderCapture *Qt3DRender::QRenderCapturePrivate::q_func()
    const': takes in Python what 'QRenderCapture
    *Qt3DRender::QRenderCapturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderCapturePrivate is created at the first use,
    not by 'Qt3DRender::QRenderCapturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderCapturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderCapturePrivate'

  #  A C++ Qt3DRender::QRenderCapturePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderCapturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderCapturePrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_waitingReplies = Field()
  m_pendingRequests = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_waitingReplies.GET
  def _getM_waitingReplies(self) -> QList[Qt3DRender.QRenderCaptureReply]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QRenderCaptureReply *>
    Qt3DRender::QRenderCapturePrivate::m_waitingReplies' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderCapturePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QRenderCaptureReply *>
    #      Qt3DRender::QRenderCapturePrivate::m_waitingReplies
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QRenderCapturePrivate16m_waitingReplies',
    )
    return QList[Qt3DRender.QRenderCaptureReply]._cuteInside(address, self)

  @m_pendingRequests.GET
  def _getM_pendingRequests(self) -> QList[Qt3DRender.QRenderCaptureRequest]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QRenderCaptureRequest>
    Qt3DRender::QRenderCapturePrivate::m_pendingRequests' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderCapturePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QRenderCaptureRequest>
    #      Qt3DRender::QRenderCapturePrivate::m_pendingRequests
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QRenderCapturePrivate17m_pendingRequests',
    )
    return QList[Qt3DRender.QRenderCaptureRequest]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_waitingReplies.SET
  def _setM_waitingReplies(
      self,
      value: QList[Qt3DRender.QRenderCaptureReply],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QRenderCaptureReply *>
    Qt3DRender::QRenderCapturePrivate::m_waitingReplies'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRenderCaptureReply](value)
    if not isinstance(value, QList[Qt3DRender.QRenderCaptureReply]):
      raise TypeException(
          'm_waitingReplies', value, QList[Qt3DRender.QRenderCaptureReply])
    #  writes the data member QList<QRenderCaptureReply *>
    #      Qt3DRender::QRenderCapturePrivate::m_waitingReplies
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QRenderCapturePrivate16m_waitingReplies',
        self._valueOf(value),
    )

  @m_pendingRequests.SET
  def _setM_pendingRequests(
      self,
      value: QList[Qt3DRender.QRenderCaptureRequest],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QRenderCaptureRequest>
    Qt3DRender::QRenderCapturePrivate::m_pendingRequests'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRenderCaptureRequest](value)
    if not isinstance(value, QList[Qt3DRender.QRenderCaptureRequest]):
      raise TypeException(
          'm_pendingRequests', value, QList[Qt3DRender.QRenderCaptureRequest])
    #  writes the data member QList<QRenderCaptureRequest>
    #      Qt3DRender::QRenderCapturePrivate::m_pendingRequests
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QRenderCapturePrivate17m_pendingRequests',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DRender.QRenderCaptureReply'], QImage)
  @overload(NoneType, QImage)
  def setImage(
      self,
      reply: Optional[Qt3DRender.QRenderCaptureReply],
      image: QImage,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderCapturePrivate::setImage(QRenderCaptureReply *reply,
    const QImage &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html#setImage

    Parameters
    ----------

    reply : Optional[Qt3DRender.QRenderCaptureReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void Qt3DRender::QRenderCapturePrivate::setImage(QRenderCaptureReply
    #      *reply, const QImage &image)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender21QRenderCapturePrivate8setImageEPNS_19QRende'
        'rCaptureReplyERK6QImage',
        self._addressOf(reply), self._valueOf(image),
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
    'Qt3DRender::QRenderCapturePrivate::QRenderCapturePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html
    """
    #  Qt3DRender::QRenderCapturePrivate::QRenderCapturePrivate()
    self._noteCreation(QRenderCapturePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QRenderCapturePrivateC1Ev',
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

  @overload(int)
  def createReply(
      self,
      captureId: int,
  ) -> Optional[Qt3DRender.QRenderCaptureReply]:
    """
    Calls Qt's 'QRenderCaptureReply
    *Qt3DRender::QRenderCapturePrivate::createReply(int captureId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html#createReply

    Parameters
    ----------

    captureId : int
      Passed on as it is.

    Returns
    -------

    Optional[Qt3DRender.QRenderCaptureReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderCaptureReply
    #      *Qt3DRender::QRenderCapturePrivate::createReply(int captureId)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QRenderCapturePrivate11createReplyEi',
        captureId,
    )
    return Qt3DRender.QRenderCaptureReply._cuteAt(address)

  @overload(int)
  def takeReply(
      self,
      captureId: int,
  ) -> Optional[Qt3DRender.QRenderCaptureReply]:
    """
    Calls Qt's 'QRenderCaptureReply
    *Qt3DRender::QRenderCapturePrivate::takeReply(int captureId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html#takeReply

    Parameters
    ----------

    captureId : int
      Passed on as it is.

    Returns
    -------

    Optional[Qt3DRender.QRenderCaptureReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderCaptureReply *Qt3DRender::QRenderCapturePrivate::takeReply(int
    #      captureId)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QRenderCapturePrivate9takeReplyEi',
        captureId,
    )
    return Qt3DRender.QRenderCaptureReply._cuteAt(address)

  @overload(WAIT['Qt3DRender.QRenderCaptureReply'])
  @overload(NoneType)
  def replyDestroyed(
      self,
      reply: Optional[Qt3DRender.QRenderCaptureReply],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QRenderCapturePrivate::replyDestroyed(QRenderCaptureReply
    *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html

    Parameters
    ----------

    reply : Optional[Qt3DRender.QRenderCaptureReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QRenderCapturePrivate::replyDestroyed(
    #      QRenderCaptureReply *reply)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender21QRenderCapturePrivate14replyDestroyedEPNS_1'
        '9QRenderCaptureReplyE',
        self._addressOf(reply),
    )

  def q_func(self) -> Optional[Qt3DRender.QRenderCapture]:
    """
    Calls Qt's 'QRenderCapture *Qt3DRender::QRenderCapturePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercaptureprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderCapture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderCapture *Qt3DRender::QRenderCapturePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QRenderCapturePrivate6q_funcEv',
    )
    return Qt3DRender.QRenderCapture._cuteAt(address)
