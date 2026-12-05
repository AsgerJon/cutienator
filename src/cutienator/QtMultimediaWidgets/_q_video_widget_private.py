"""
QVideoWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaWidgets/6.12.0/QtMultimediaWidgets/private/qvideowidget_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVideoWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QVideoWidget

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVideoWidgetPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoWidgetPrivate: a plain Python object standing
  in front of one C++ QVideoWidgetPrivate.

  C++ hands a QVideoWidgetPrivate around as a copy, so every C++
  QVideoWidgetPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVideoWidgetPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QVideoWidgetPrivate that Python can read are attributes, 8 in all: 'q_ptr',
  'nonFullScreenFlags', 'wasFullScreen', 'nonFullscreenPos', 'videoWindow',
  'fakeVideoSink', 'windowContainer', 'isEglfs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVideoWidget *QVideoWidgetPrivate::q_func() const': takes in
    Python what 'QVideoWidget *QVideoWidgetPrivate::q_func()' takes.
  - Qt's 'QVideoWidgetPrivate::~QVideoWidgetPrivate()': the destructor:
    Python removes its C++ QVideoWidgetPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QVideoWidgetPrivate is created at the first use, not by
    'QVideoWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVideoWidgetPrivate back gives a copy the ritual made
    for Python, in a new cute QVideoWidgetPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoWidgetPrivate'

  #  Qt's '~QVideoWidgetPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QVideoWidgetPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QVideoWidgetPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoWidgetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  nonFullScreenFlags = Field()
  wasFullScreen = Field()
  nonFullscreenPos = Field()
  videoWindow = Field()
  fakeVideoSink = Field()
  windowContainer = Field()
  isEglfs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QVideoWidget]:
    """
    Reads Qt's data member 'QVideoWidget * QVideoWidgetPrivate::q_ptr'.
    """
    #  reads the data member QVideoWidget * QVideoWidgetPrivate::q_ptr
    address = self.uglySide.call('ritual_get_19QVideoWidgetPrivate5q_ptr')
    from . import QVideoWidget
    return QVideoWidget._cuteAt(address)

  @nonFullScreenFlags.GET
  def _getNonFullScreenFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags
    QVideoWidgetPrivate::nonFullScreenFlags'.
    """
    #  reads the data member Qt::WindowFlags
    #      QVideoWidgetPrivate::nonFullScreenFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate18nonFullScreenFlags',
    ))

  @wasFullScreen.GET
  def _getWasFullScreen(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWidgetPrivate::wasFullScreen'.
    """
    #  reads the data member bool QVideoWidgetPrivate::wasFullScreen
    return self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate13wasFullScreen',
    )

  @nonFullscreenPos.GET
  def _getNonFullscreenPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QVideoWidgetPrivate::nonFullscreenPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVideoWidgetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QVideoWidgetPrivate::nonFullscreenPos
    address = self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate16nonFullscreenPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @videoWindow.GET
  def _getVideoWindow(self) -> Optional[QVideoWindow]:
    """
    Reads Qt's data member 'QVideoWindow * QVideoWidgetPrivate::videoWindow'.
    """
    #  reads the data member QVideoWindow * QVideoWidgetPrivate::videoWindow
    address = self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate11videoWindow',
    )
    from ..QtMultimedia import QVideoWindow
    return QVideoWindow._cuteAt(address)

  @fakeVideoSink.GET
  def _getFakeVideoSink(self) -> Optional[QVideoSink]:
    """
    Reads Qt's data member 'QVideoSink * QVideoWidgetPrivate::fakeVideoSink'.
    """
    #  reads the data member QVideoSink * QVideoWidgetPrivate::fakeVideoSink
    address = self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate13fakeVideoSink',
    )
    from ..QtMultimedia import QVideoSink
    return QVideoSink._cuteAt(address)

  @windowContainer.GET
  def _getWindowContainer(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QVideoWidgetPrivate::windowContainer'.
    """
    #  reads the data member QWidget * QVideoWidgetPrivate::windowContainer
    address = self.uglySide.call(
        'ritual_get_19QVideoWidgetPrivate15windowContainer',
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @isEglfs.GET
  def _getIsEglfs(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWidgetPrivate::isEglfs'.
    """
    #  reads the data member bool QVideoWidgetPrivate::isEglfs
    return self.uglySide.call('ritual_get_19QVideoWidgetPrivate7isEglfs')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QVideoWidget) -> None:
    """
    Writes Qt's data member 'QVideoWidget * QVideoWidgetPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoWidget
    if not isinstance(value, (QVideoWidget, NoneType)):
      raise TypeException('q_ptr', value, QVideoWidget, NoneType)
    #  writes the data member QVideoWidget * QVideoWidgetPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate5q_ptr', self._addressOf(value),
    )

  @nonFullScreenFlags.SET
  def _setNonFullScreenFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags
    QVideoWidgetPrivate::nonFullScreenFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('nonFullScreenFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags
    #      QVideoWidgetPrivate::nonFullScreenFlags
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate18nonFullScreenFlags', value.value,
    )

  @wasFullScreen.SET
  def _setWasFullScreen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWidgetPrivate::wasFullScreen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasFullScreen', value, bool)
    #  writes the data member bool QVideoWidgetPrivate::wasFullScreen
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate13wasFullScreen', value,
    )

  @nonFullscreenPos.SET
  def _setNonFullscreenPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QVideoWidgetPrivate::nonFullscreenPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('nonFullscreenPos', value, QPoint)
    #  writes the data member QPoint QVideoWidgetPrivate::nonFullscreenPos
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate16nonFullscreenPos',
        self._valueOf(value),
    )

  @videoWindow.SET
  def _setVideoWindow(self, value: QVideoWindow) -> None:
    """
    Writes Qt's data member 'QVideoWindow *
    QVideoWidgetPrivate::videoWindow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtMultimedia import QVideoWindow
    if not isinstance(value, (QVideoWindow, NoneType)):
      raise TypeException('videoWindow', value, QVideoWindow, NoneType)
    #  writes the data member QVideoWindow * QVideoWidgetPrivate::videoWindow
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate11videoWindow',
        self._addressOf(value),
    )

  @fakeVideoSink.SET
  def _setFakeVideoSink(self, value: QVideoSink) -> None:
    """
    Writes Qt's data member 'QVideoSink *
    QVideoWidgetPrivate::fakeVideoSink'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtMultimedia import QVideoSink
    if not isinstance(value, (QVideoSink, NoneType)):
      raise TypeException('fakeVideoSink', value, QVideoSink, NoneType)
    #  writes the data member QVideoSink * QVideoWidgetPrivate::fakeVideoSink
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate13fakeVideoSink',
        self._addressOf(value),
    )

  @windowContainer.SET
  def _setWindowContainer(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QVideoWidgetPrivate::windowContainer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('windowContainer', value, QWidget, NoneType)
    #  writes the data member QWidget * QVideoWidgetPrivate::windowContainer
    self.uglySide.call(
        'ritual_set_19QVideoWidgetPrivate15windowContainer',
        self._addressOf(value),
    )

  @isEglfs.SET
  def _setIsEglfs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWidgetPrivate::isEglfs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isEglfs', value, bool)
    #  writes the data member bool QVideoWidgetPrivate::isEglfs
    self.uglySide.call('ritual_set_19QVideoWidgetPrivate7isEglfs', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVideoWidgetPrivate:
    """
    Gives a new QVideoWidgetPrivate made by Qt's copy constructor: a C++
    QVideoWidgetPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QVideoWidgetPrivate(self)

  def __deepcopy__(self, memo: dict) -> QVideoWidgetPrivate:
    """As '__copy__': C++ copies a QVideoWidgetPrivate whole."""
    return QVideoWidgetPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVideoWidgetPrivate::QVideoWidgetPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowidgetprivate.html#QVideoWidgetPrivate
    """
    #  QVideoWidgetPrivate::QVideoWidgetPrivate()
    self._noteCreation(QVideoWidgetPrivate, lambda: Rituals.callFrom(
        'QtMultimediaWidgets', 'ritual_ZN19QVideoWidgetPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVideoWidgetPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QVideoWidgetPrivate::QVideoWidgetPrivate(const QVideoWidgetPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowidgetprivate.html#QVideoWidgetPrivate

    Parameters
    ----------

    other : QVideoWidgetPrivate
      Passed on as a value: Qt reads the C++ QVideoWidgetPrivate, which stays
      Python's own.
    """
    #  QVideoWidgetPrivate::QVideoWidgetPrivate(const QVideoWidgetPrivate
    #      &other)
    self._noteCreation(QVideoWidgetPrivate, lambda: Rituals.callFrom(
        'QtMultimediaWidgets', 'ritual_ZN19QVideoWidgetPrivateC1ERKS_',
        self._valueOf(other),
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

  def q_func(self) -> Optional[QVideoWidget]:
    """
    Calls Qt's 'QVideoWidget *QVideoWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowidgetprivate.html#q_func

    Returns
    -------

    Optional[QVideoWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVideoWidget *QVideoWidgetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QVideoWidgetPrivate6q_funcEv')
    from . import QVideoWidget
    return QVideoWidget._cuteAt(address)
