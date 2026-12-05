"""
QQuickRenderControlPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrendercontrol_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickRenderControlPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage, QWindow
  from . import QQuickGraphicsConfiguration, QQuickRenderControl
  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickGraphicsConfiguration = WAIT['QQuickGraphicsConfiguration']
  QQuickRenderControl = WAIT['QQuickRenderControl']
  QQuickWindow = WAIT['QQuickWindow']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRenderControlPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickRenderControlPrivate: a plain Python object
  standing in front of one C++ QQuickRenderControlPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickRenderControlPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRenderControlPrivate that has a ritual and
  that Python can call so far, 12 names in all: 'q_func', 'get',
  'isRenderWindowFor', 'isFocusWindowFor', 'isRenderWindow', 'cleanup',
  'windowDestroyed', 'update', 'maybeUpdate', 'initRhi', 'resetRhi', 'grab'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQuickRenderControlPrivate that Python can read are attributes, 10 in
  all: 'q', 'initialized', 'window', 'rc', 'rhi', 'ownRhi', 'cb',
  'offscreenSurface', 'sampleCount', 'frameStatus'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRenderControl *QQuickRenderControlPrivate::q_func()
    const': takes in Python what 'QQuickRenderControl
    *QQuickRenderControlPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickRenderControlPrivate is created at the first use, not by
    'QQuickRenderControlPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRenderControlPrivate.
  """

  #  The enums Qt writes inside QQuickRenderControlPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class FrameStatus(CuteNum):
    """
    The enum 'QQuickRenderControlPrivate::FrameStatus' of Qt, with the 4
    names Qt gives in it.
    """

    NotRecordingFrame = Kee[int](0)
    RecordingFrame = Kee[int](1)
    DeviceLostInBeginFrame = Kee[int](2)
    ErrorInBeginFrame = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickRenderControl)
  @overload(NoneType)
  def get(
      renderControl: Optional[QQuickRenderControl],
  ) -> Optional[QQuickRenderControlPrivate]:
    """
    Calls Qt's 'QQuickRenderControlPrivate
    *QQuickRenderControlPrivate::get(QQuickRenderControl *renderControl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#get

    Parameters
    ----------

    renderControl : Optional[QQuickRenderControl]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickRenderControlPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRenderControlPrivate
    #      *QQuickRenderControlPrivate::get(QQuickRenderControl
    #      *renderControl)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickRenderControlPrivate3getEP19QQuickRenderControl',
        CuteMixin._addressOf(renderControl),
    )
    return QQuickRenderControlPrivate._cuteAt(address)

  @staticmethod
  @overload(QQuickWindow, QWindow)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QWindow)
  @overload(NoneType, NoneType)
  def isRenderWindowFor(
      quickWin: Optional[QQuickWindow],
      renderWin: Optional[QWindow],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickRenderControlPrivate::isRenderWindowFor(QQuickWindow *quickWin,
    const QWindow *renderWin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#isRenderWindowFor

    Parameters
    ----------

    quickWin : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderWin : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickRenderControlPrivate::isRenderWindowFor(QQuickWindow
    #      *quickWin, const QWindow *renderWin)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickRenderControlPrivate17isRenderWindowForEP12QQuick'
        'WindowPK7QWindow',
        CuteMixin._addressOf(quickWin), CuteMixin._addressOf(renderWin),
    )

  @staticmethod
  @overload(QQuickWindow, QWindow)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QWindow)
  @overload(NoneType, NoneType)
  def isFocusWindowFor(
      quickWindow: Optional[QQuickWindow],
      focusWindow: Optional[QWindow],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickRenderControlPrivate::isFocusWindowFor(QQuickWindow *quickWindow,
    const QWindow *focusWindow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#isFocusWindowFor

    Parameters
    ----------

    quickWindow : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    focusWindow : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickRenderControlPrivate::isFocusWindowFor(QQuickWindow
    #      *quickWindow, const QWindow *focusWindow)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickRenderControlPrivate16isFocusWindowForEP12QQuickW'
        'indowPK7QWindow',
        CuteMixin._addressOf(quickWindow), CuteMixin._addressOf(focusWindow),
    )

  @staticmethod
  def cleanup() -> None:
    """
    Calls Qt's 'void QQuickRenderControlPrivate::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#cleanup
    """
    #  void QQuickRenderControlPrivate::cleanup()
    Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickRenderControlPrivate7cleanupEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRenderControlPrivate'

  #  What C++ makes a QQuickRenderControlPrivate of, unasked, where a
  #  QQuickRenderControlPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickRenderControlPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickRenderControl',)

  #  A C++ QQuickRenderControlPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRenderControlPrivate'

  #  The functions Qt calls itself that QQuickRenderControlPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'isRenderWindow': (
          ('_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWindow',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRenderControlPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q = Field()
  initialized = Field()
  window = Field()
  rc = Field()
  rhi = Field()
  ownRhi = Field()
  cb = Field()
  offscreenSurface = Field()
  sampleCount = Field()
  frameStatus = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QQuickRenderControl]:
    """
    Reads Qt's data member 'QQuickRenderControl *
    QQuickRenderControlPrivate::q'.
    """
    #  reads the data member QQuickRenderControl *
    #      QQuickRenderControlPrivate::q
    address = self.uglySide.call('ritual_get_26QQuickRenderControlPrivate1q')
    from . import QQuickRenderControl
    return QQuickRenderControl._cuteAt(address)

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRenderControlPrivate::initialized'.
    """
    #  reads the data member bool QQuickRenderControlPrivate::initialized
    return self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate11initialized',
    )

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    QQuickRenderControlPrivate::window'.
    """
    #  reads the data member QQuickWindow *
    #      QQuickRenderControlPrivate::window
    address = self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate6window',
    )
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @rc.GET
  def _getRc(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext *
    QQuickRenderControlPrivate::rc'.
    """
    #  reads the data member QSGRenderContext *
    #      QQuickRenderControlPrivate::rc
    address = self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate2rc',
    )
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @rhi.GET
  def _getRhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QQuickRenderControlPrivate::rhi'.
    """
    #  reads the data member QRhi * QQuickRenderControlPrivate::rhi
    address = self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate3rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @ownRhi.GET
  def _getOwnRhi(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRenderControlPrivate::ownRhi'.
    """
    #  reads the data member bool QQuickRenderControlPrivate::ownRhi
    return self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate6ownRhi',
    )

  @cb.GET
  def _getCb(self) -> Optional[QRhiCommandBuffer]:
    """
    Reads Qt's data member 'QRhiCommandBuffer *
    QQuickRenderControlPrivate::cb'.
    """
    #  reads the data member QRhiCommandBuffer *
    #      QQuickRenderControlPrivate::cb
    address = self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate2cb',
    )
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @offscreenSurface.GET
  def _getOffscreenSurface(self) -> Optional[QOffscreenSurface]:
    """
    Reads Qt's data member 'QOffscreenSurface *
    QQuickRenderControlPrivate::offscreenSurface'.
    """
    #  reads the data member QOffscreenSurface *
    #      QQuickRenderControlPrivate::offscreenSurface
    address = self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate16offscreenSurface',
    )
    from ..QtGui import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  @sampleCount.GET
  def _getSampleCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickRenderControlPrivate::sampleCount'.
    """
    #  reads the data member int QQuickRenderControlPrivate::sampleCount
    return self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate11sampleCount',
    )

  @frameStatus.GET
  def _getFrameStatus(self) -> FrameStatus:
    """
    Reads Qt's data member 'QQuickRenderControlPrivate::FrameStatus
    QQuickRenderControlPrivate::frameStatus'.
    """
    #  reads the data member FrameStatus
    #      QQuickRenderControlPrivate::frameStatus
    return QQuickRenderControlPrivate.FrameStatus(self.uglySide.call(
        'ritual_get_26QQuickRenderControlPrivate11frameStatus',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QQuickRenderControl) -> None:
    """
    Writes Qt's data member 'QQuickRenderControl *
    QQuickRenderControlPrivate::q'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickRenderControl
    if not isinstance(value, (QQuickRenderControl, NoneType)):
      raise TypeException('q', value, QQuickRenderControl, NoneType)
    #  writes the data member QQuickRenderControl *
    #      QQuickRenderControlPrivate::q
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate1q', self._addressOf(value),
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRenderControlPrivate::initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool QQuickRenderControlPrivate::initialized
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate11initialized', value,
    )

  @window.SET
  def _setWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    QQuickRenderControlPrivate::window'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      QQuickRenderControlPrivate::window
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate6window',
        self._addressOf(value),
    )

  @rc.SET
  def _setRc(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext *
    QQuickRenderControlPrivate::rc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('rc', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext *
    #      QQuickRenderControlPrivate::rc
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate2rc', self._addressOf(value),
    )

  @rhi.SET
  def _setRhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QQuickRenderControlPrivate::rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QQuickRenderControlPrivate::rhi
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate3rhi',
        self._addressOf(value),
    )

  @ownRhi.SET
  def _setOwnRhi(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRenderControlPrivate::ownRhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownRhi', value, bool)
    #  writes the data member bool QQuickRenderControlPrivate::ownRhi
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate6ownRhi', value,
    )

  @cb.SET
  def _setCb(self, value: QRhiCommandBuffer) -> None:
    """
    Writes Qt's data member 'QRhiCommandBuffer *
    QQuickRenderControlPrivate::cb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiCommandBuffer
    if not isinstance(value, (QRhiCommandBuffer, NoneType)):
      raise TypeException('cb', value, QRhiCommandBuffer, NoneType)
    #  writes the data member QRhiCommandBuffer *
    #      QQuickRenderControlPrivate::cb
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate2cb', self._addressOf(value),
    )

  @offscreenSurface.SET
  def _setOffscreenSurface(self, value: QOffscreenSurface) -> None:
    """
    Writes Qt's data member 'QOffscreenSurface *
    QQuickRenderControlPrivate::offscreenSurface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOffscreenSurface
    if not isinstance(value, (QOffscreenSurface, NoneType)):
      raise TypeException(
          'offscreenSurface', value, QOffscreenSurface, NoneType)
    #  writes the data member QOffscreenSurface *
    #      QQuickRenderControlPrivate::offscreenSurface
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate16offscreenSurface',
        self._addressOf(value),
    )

  @sampleCount.SET
  def _setSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRenderControlPrivate::sampleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sampleCount', value, int)
    #  writes the data member int QQuickRenderControlPrivate::sampleCount
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate11sampleCount', value,
    )

  @frameStatus.SET
  def _setFrameStatus(self, value: FrameStatus) -> None:
    """
    Writes Qt's data member 'QQuickRenderControlPrivate::FrameStatus
    QQuickRenderControlPrivate::frameStatus'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRenderControlPrivate.FrameStatus):
      raise TypeException(
          'frameStatus', value, QQuickRenderControlPrivate.FrameStatus)
    #  writes the data member FrameStatus
    #      QQuickRenderControlPrivate::frameStatus
    self.uglySide.call(
        'ritual_set_26QQuickRenderControlPrivate11frameStatus', value.value,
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

  @overload(QQuickRenderControl)
  @overload(NoneType)
  def __init__(self, renderControl: Optional[QQuickRenderControl]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRenderControlPrivate::QQuickRenderControlPrivate(
    QQuickRenderControl *renderControl)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html

    Parameters
    ----------

    renderControl : Optional[QQuickRenderControl]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickRenderControlPrivate::QQuickRenderControlPrivate(
    #      QQuickRenderControl *renderControl)
    self._noteCreation(QQuickRenderControlPrivate, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickRenderControlPrivateC1EP19QQuickRenderControl',
        self._addressOf(renderControl),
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

  def q_func(self) -> Optional[QQuickRenderControl]:
    """
    Calls Qt's 'QQuickRenderControl *QQuickRenderControlPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#q_func

    Returns
    -------

    Optional[QQuickRenderControl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRenderControl *QQuickRenderControlPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate6q_funcEv',
    )
    from . import QQuickRenderControl
    return QQuickRenderControl._cuteAt(address)

  @overload(QWindow)
  @overload(NoneType)
  def isRenderWindow(self, w: Optional[QWindow]) -> bool:
    """
    Calls Qt's 'bool QQuickRenderControlPrivate::isRenderWindow(const QWindow
    *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#isRenderWindow

    Parameters
    ----------

    w : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickRenderControlPrivate::isRenderWindow(const QWindow *w)
    ritual = (
        'ritual_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickRenderControlPrivate14isRenderWindowEPK7QWi'
          'ndow')
    return self.uglySide.call(ritual, self._addressOf(w))

  def windowDestroyed(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControlPrivate::windowDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#windowDestroyed
    """
    #  void QQuickRenderControlPrivate::windowDestroyed()
    self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate15windowDestroyedEv',
    )

  def update(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControlPrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#update
    """
    #  void QQuickRenderControlPrivate::update()
    self.uglySide.call('ritual_ZN26QQuickRenderControlPrivate6updateEv')

  def maybeUpdate(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControlPrivate::maybeUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#maybeUpdate
    """
    #  void QQuickRenderControlPrivate::maybeUpdate()
    self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate11maybeUpdateEv',
    )

  def initRhi(self) -> bool:
    """
    Calls Qt's 'bool QQuickRenderControlPrivate::initRhi()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#initRhi
    """
    #  bool QQuickRenderControlPrivate::initRhi()
    return self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate7initRhiEv',
    )

  @overload(QQuickGraphicsConfiguration)
  def resetRhi(self, config: QQuickGraphicsConfiguration) -> None:
    """
    Calls Qt's 'void QQuickRenderControlPrivate::resetRhi(const
    QQuickGraphicsConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#resetRhi

    Parameters
    ----------

    config : QQuickGraphicsConfiguration
      Passed on as a value: Qt reads the C++ QQuickGraphicsConfiguration,
      which stays Python's own.
    """
    #  void QQuickRenderControlPrivate::resetRhi(const
    #      QQuickGraphicsConfiguration &config)
    self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate8resetRhiERK27QQuickGraphicsC'
        'onfiguration',
        self._valueOf(config),
    )

  def grab(self) -> QImage:
    """
    Calls Qt's 'QImage QQuickRenderControlPrivate::grab()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrolprivate.html#grab

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QQuickRenderControlPrivate::grab()
    address = self.uglySide.call(
        'ritual_ZN26QQuickRenderControlPrivate4grabEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)
