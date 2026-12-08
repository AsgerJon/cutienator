"""
QSGThreadedRenderLoop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgthreadedrenderloop_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGThreadedRenderLoop to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet
from . import QSGRenderLoop

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QAnimationDriver, QEvent, QMetaObject, QRunnable
  from ..QtGui import QImage
  from . import QQuickWindow, QSGContext, QSGRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QQuickWindow = WAIT['QQuickWindow']
  QRunnable = WAIT['QRunnable']
  QSGContext = WAIT['QSGContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGThreadedRenderLoop(QSGRenderLoop):
  """
  The cute side of Qt's QSGThreadedRenderLoop: a plain Python object standing
  in front of one C++ QSGThreadedRenderLoop.

  It is built on the cute 'QSGRenderLoop', as Qt's QSGThreadedRenderLoop is
  built on Qt's QSGRenderLoop, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGThreadedRenderLoop that has a ritual and that
  Python can call so far, 25 names in all: 'metaObject', 'show', 'hide',
  'resize', 'windowDestroyed', 'exposureChanged', 'grab', 'update',
  'maybeUpdate', 'handleUpdateRequest', 'sceneGraphContext',
  'createRenderContext', 'animationDriver', 'releaseResources', 'event',
  'postJob', 'interleaveIncubation', 'animationStarted', 'animationStopped',
  'windowFor', 'anyoneShowing', 'startOrStopAnimationTimer',
  'postUpdateRequest', 'releaseSwapchain', 'eventFilter'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QSGThreadedRenderLoop that Python can read
  are attributes, 7 in all: 'sg', 'pendingRenderContexts',
  'm_animation_driver', 'm_windows', 'm_animation_timer', 'm_lockedForSync',
  'm_inPolish'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGThreadedRenderLoop::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSGThreadedRenderLoop::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGThreadedRenderLoop::~QSGThreadedRenderLoop()': the destructor:
    Python never removes a C++ QSGThreadedRenderLoop.

  What has no ritual
  ------------------

  12 of the 40 functions Qt declares: 5 not a gap; 5 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 2
  leans on 'QSGThreadedRenderLoop.

  What to expect
  --------------

  - The C++ QSGThreadedRenderLoop is created at the first use, not by
    'QSGThreadedRenderLoop(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGThreadedRenderLoop.
  - Qt tells when it has removed the C++ QSGThreadedRenderLoop. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGThreadedRenderLoop that has no cute function yet,
    '__init__', 'handleExposure', 'handleObscurity', 'polishAndSync', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSGThreadedRenderLoop, each a class in here
  #  as in C++.

  class Window(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGThreadedRenderLoop::Window: a plain Python
    object standing in front of one C++ QSGThreadedRenderLoop::Window.

    C++ hands a QSGThreadedRenderLoop::Window around as a copy, so every C++
    QSGThreadedRenderLoop::Window behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGThreadedRenderLoop::Window yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGThreadedRenderLoop::Window that Python can read are attributes, 9 in
    all: 'window', 'thread', 'actualWindowFormat',
    'timeBetweenPolishAndSyncs', 'psTimeAccumulator', 'psTimeSampleCount',
    'updateDuringSync', 'forceRenderPass', 'badVSync'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGThreadedRenderLoop::Window::~Window()': the destructor: Python
      removes its C++ QSGThreadedRenderLoop::Window by it, and has no other
      use for it.
    - Qt's 'writes the data member QSGRenderThread *
      QSGThreadedRenderLoop::Window::thread': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QSGThreadedRenderLoop::Window is created at the first use, not
      by 'QSGThreadedRenderLoop::Window(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGThreadedRenderLoop::Window back gives a copy the
      ritual made for Python, in a new cute QSGThreadedRenderLoop::Window.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGThreadedRenderLoop::Window'

    #  Qt's '~QSGThreadedRenderLoop::Window()'. Naming it makes this a value
    #  class: Python owns every C++ QSGThreadedRenderLoop::Window behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QSGThreadedRenderLoop6WindowD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGThreadedRenderLoop::Window, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()
    thread = Field()
    actualWindowFormat = Field()
    timeBetweenPolishAndSyncs = Field()
    psTimeAccumulator = Field()
    psTimeSampleCount = Field()
    updateDuringSync = Field()
    forceRenderPass = Field()
    badVSync = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QQuickWindow]:
      """
      Reads Qt's data member 'QQuickWindow *
      QSGThreadedRenderLoop::Window::window'.
      """
      #  reads the data member QQuickWindow *
      #      QSGThreadedRenderLoop::Window::window
      address = self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window6window',
      )
      from . import QQuickWindow
      return QQuickWindow._cuteAt(address)

    @thread.GET
    def _getThread(self) -> Optional[int]:
      """
      Reads Qt's data member 'QSGRenderThread *
      QSGThreadedRenderLoop::Window::thread'.
      """
      #  reads the data member QSGRenderThread *
      #      QSGThreadedRenderLoop::Window::thread
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window6thread',
      )

    @actualWindowFormat.GET
    def _getActualWindowFormat(self) -> QSurfaceFormat:
      """
      Reads Qt's data member 'QSurfaceFormat
      QSGThreadedRenderLoop::Window::actualWindowFormat' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGThreadedRenderLoop::Window. It keeps this object alive
      while it is held.
      """
      #  reads the data member QSurfaceFormat
      #      QSGThreadedRenderLoop::Window::actualWindowFormat
      address = self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window18actualWindowFormat',
      )
      from ..QtGui import QSurfaceFormat
      return QSurfaceFormat._cuteInside(address, self)

    @timeBetweenPolishAndSyncs.GET
    def _getTimeBetweenPolishAndSyncs(self) -> QElapsedTimer:
      """
      Reads Qt's data member 'QElapsedTimer
      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSGThreadedRenderLoop::Window. It keeps this object
      alive while it is held.
      """
      #  reads the data member QElapsedTimer
      #      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs
      address = self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window25timeBetweenPolishAndS'
          'yncs',
      )
      from ..QtCore import QElapsedTimer
      return QElapsedTimer._cuteInside(address, self)

    @psTimeAccumulator.GET
    def _getPsTimeAccumulator(self) -> float:
      """
      Reads Qt's data member 'float
      QSGThreadedRenderLoop::Window::psTimeAccumulator'.
      """
      #  reads the data member float
      #      QSGThreadedRenderLoop::Window::psTimeAccumulator
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window17psTimeAccumulator',
      )

    @psTimeSampleCount.GET
    def _getPsTimeSampleCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSGThreadedRenderLoop::Window::psTimeSampleCount'.
      """
      #  reads the data member int
      #      QSGThreadedRenderLoop::Window::psTimeSampleCount
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window17psTimeSampleCount',
      )

    @updateDuringSync.GET
    def _getUpdateDuringSync(self) -> int:
      """
      Reads Qt's data member 'uint
      QSGThreadedRenderLoop::Window::updateDuringSync'.
      """
      #  reads the data member uint
      #      QSGThreadedRenderLoop::Window::updateDuringSync
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window16updateDuringSync',
      )

    @forceRenderPass.GET
    def _getForceRenderPass(self) -> int:
      """
      Reads Qt's data member 'uint
      QSGThreadedRenderLoop::Window::forceRenderPass'.
      """
      #  reads the data member uint
      #      QSGThreadedRenderLoop::Window::forceRenderPass
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window15forceRenderPass',
      )

    @badVSync.GET
    def _getBadVSync(self) -> int:
      """
      Reads Qt's data member 'uint QSGThreadedRenderLoop::Window::badVSync'.
      """
      #  reads the data member uint QSGThreadedRenderLoop::Window::badVSync
      return self.uglySide.call(
          'ritual_get_21QSGThreadedRenderLoop6Window8badVSync',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.SET
    def _setWindow(self, value: QQuickWindow) -> None:
      """
      Writes Qt's data member 'QQuickWindow *
      QSGThreadedRenderLoop::Window::window'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickWindow
      if not isinstance(value, (QQuickWindow, NoneType)):
        raise TypeException('window', value, QQuickWindow, NoneType)
      #  writes the data member QQuickWindow *
      #      QSGThreadedRenderLoop::Window::window
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window6window',
          self._addressOf(value),
      )

    @actualWindowFormat.SET
    def _setActualWindowFormat(self, value: QSurfaceFormat) -> None:
      """
      Writes Qt's data member 'QSurfaceFormat
      QSGThreadedRenderLoop::Window::actualWindowFormat'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QSurfaceFormat
      if not isinstance(value, QSurfaceFormat):
        raise TypeException('actualWindowFormat', value, QSurfaceFormat)
      #  writes the data member QSurfaceFormat
      #      QSGThreadedRenderLoop::Window::actualWindowFormat
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window18actualWindowFormat',
          self._valueOf(value),
      )

    @timeBetweenPolishAndSyncs.SET
    def _setTimeBetweenPolishAndSyncs(self, value: QElapsedTimer) -> None:
      """
      Writes Qt's data member 'QElapsedTimer
      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QElapsedTimer
      if not isinstance(value, QElapsedTimer):
        raise TypeException(
            'timeBetweenPolishAndSyncs', value, QElapsedTimer)
      #  writes the data member QElapsedTimer
      #      QSGThreadedRenderLoop::Window::timeBetweenPolishAndSyncs
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window25timeBetweenPolishAndS'
          'yncs',
          self._valueOf(value),
      )

    @psTimeAccumulator.SET
    def _setPsTimeAccumulator(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGThreadedRenderLoop::Window::psTimeAccumulator'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('psTimeAccumulator', value, int, float)
      #  writes the data member float
      #      QSGThreadedRenderLoop::Window::psTimeAccumulator
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window17psTimeAccumulator',
          value,
      )

    @psTimeSampleCount.SET
    def _setPsTimeSampleCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGThreadedRenderLoop::Window::psTimeSampleCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('psTimeSampleCount', value, int)
      #  writes the data member int
      #      QSGThreadedRenderLoop::Window::psTimeSampleCount
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window17psTimeSampleCount',
          value,
      )

    @updateDuringSync.SET
    def _setUpdateDuringSync(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QSGThreadedRenderLoop::Window::updateDuringSync'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('updateDuringSync', value, int)
      #  writes the data member uint
      #      QSGThreadedRenderLoop::Window::updateDuringSync
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window16updateDuringSync',
          value,
      )

    @forceRenderPass.SET
    def _setForceRenderPass(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QSGThreadedRenderLoop::Window::forceRenderPass'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('forceRenderPass', value, int)
      #  writes the data member uint
      #      QSGThreadedRenderLoop::Window::forceRenderPass
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window15forceRenderPass',
          value,
      )

    @badVSync.SET
    def _setBadVSync(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QSGThreadedRenderLoop::Window::badVSync'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('badVSync', value, int)
      #  writes the data member uint QSGThreadedRenderLoop::Window::badVSync
      self.uglySide.call(
          'ritual_set_21QSGThreadedRenderLoop6Window8badVSync', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Window:
      """
      Gives a new QSGThreadedRenderLoop::Window made by Qt's copy
      constructor: a C++ QSGThreadedRenderLoop::Window of its own, which
      Python owns, holding what this one holds.
      """
      return QSGThreadedRenderLoop.Window(self)

    def __deepcopy__(self, memo: dict) -> Window:
      """As '__copy__': C++ copies a QSGThreadedRenderLoop::Window whole."""
      return QSGThreadedRenderLoop.Window(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGThreadedRenderLoop::Window::Window()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgthreadedrenderloop-window.html#Window
      """
      #  QSGThreadedRenderLoop::Window::Window()
      self._noteCreation(
          QSGThreadedRenderLoop.Window, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN21QSGThreadedRenderLoop6WindowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGThreadedRenderLoop.Window) -> None:
      """
      Notes what was given, for Qt's
      'QSGThreadedRenderLoop::Window::Window(const
      QSGThreadedRenderLoop::Window &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgthreadedrenderloop-window.html#Window

      Parameters
      ----------

      other : QSGThreadedRenderLoop.Window
        Passed on as a value: Qt reads the C++ QSGThreadedRenderLoop::Window,
        which stays Python's own.
      """
      #  QSGThreadedRenderLoop::Window::Window(const
      #      QSGThreadedRenderLoop::Window &other)
      self._noteCreation(
          QSGThreadedRenderLoop.Window, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN21QSGThreadedRenderLoop6WindowC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QSGThreadedRenderLoop::Window>': the list of
  #  QSGThreadedRenderLoop::Window, which 'QList[Window]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QSGThreadedRenderLoop::Window.
  QList.createSpecialization(
      Window, 'value',
      make='ritual_list_make_QSGThreadedRenderLoop__Window',
      add='ritual_list_add_QSGThreadedRenderLoop__Window',
      size='ritual_list_size_QSGThreadedRenderLoop__Window',
      at='ritual_list_at_QSGThreadedRenderLoop__Window',
      drop='ritual_list_drop_QSGThreadedRenderLoop__Window',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGThreadedRenderLoop'

  #  A C++ QSGThreadedRenderLoop Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGThreadedRenderLoop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGThreadedRenderLoop, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sg = Field()
  pendingRenderContexts = Field()
  m_animation_driver = Field()
  m_windows = Field()
  m_animation_timer = Field()
  m_lockedForSync = Field()
  m_inPolish = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sg.GET
  def _getSg(self) -> Optional[QSGContext]:
    """
    Reads Qt's data member 'QSGContext * QSGThreadedRenderLoop::sg'.
    """
    #  reads the data member QSGContext * QSGThreadedRenderLoop::sg
    address = self.uglySide.call('ritual_get_21QSGThreadedRenderLoop2sg')
    from . import QSGContext
    return QSGContext._cuteAt(address)

  @pendingRenderContexts.GET
  def _getPendingRenderContexts(self) -> QSet[QSGRenderContext]:
    """
    Reads Qt's data member 'QSet<QSGRenderContext *>
    QSGThreadedRenderLoop::pendingRenderContexts' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGThreadedRenderLoop. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSGRenderContext *>
    #      QSGThreadedRenderLoop::pendingRenderContexts
    address = self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop21pendingRenderContexts',
    )
    from . import QSGRenderContext
    return QSet[QSGRenderContext]._cuteInside(address, self)

  @m_animation_driver.GET
  def _getM_animation_driver(self) -> Optional[QAnimationDriver]:
    """
    Reads Qt's data member 'QAnimationDriver *
    QSGThreadedRenderLoop::m_animation_driver'.
    """
    #  reads the data member QAnimationDriver *
    #      QSGThreadedRenderLoop::m_animation_driver
    address = self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop18m_animation_driver',
    )
    from ..QtCore import QAnimationDriver
    return QAnimationDriver._cuteAt(address)

  @m_windows.GET
  def _getM_windows(self) -> QList[Window]:
    """
    Reads Qt's data member 'QList<QSGThreadedRenderLoop::Window>
    QSGThreadedRenderLoop::m_windows' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGThreadedRenderLoop. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Window> QSGThreadedRenderLoop::m_windows
    address = self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop9m_windows',
    )
    return QList[QSGThreadedRenderLoop.Window]._cuteInside(address, self)

  @m_animation_timer.GET
  def _getM_animation_timer(self) -> int:
    """
    Reads Qt's data member 'int QSGThreadedRenderLoop::m_animation_timer'.
    """
    #  reads the data member int QSGThreadedRenderLoop::m_animation_timer
    return self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop17m_animation_timer',
    )

  @m_lockedForSync.GET
  def _getM_lockedForSync(self) -> bool:
    """
    Reads Qt's data member 'bool QSGThreadedRenderLoop::m_lockedForSync'.
    """
    #  reads the data member bool QSGThreadedRenderLoop::m_lockedForSync
    return self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop15m_lockedForSync',
    )

  @m_inPolish.GET
  def _getM_inPolish(self) -> bool:
    """
    Reads Qt's data member 'bool QSGThreadedRenderLoop::m_inPolish'.
    """
    #  reads the data member bool QSGThreadedRenderLoop::m_inPolish
    return self.uglySide.call(
        'ritual_get_21QSGThreadedRenderLoop10m_inPolish',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGThreadedRenderLoop::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGThreadedRenderLoop::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QSGThreadedRenderLoop10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sceneGraphContext(self) -> Optional[QSGContext]:
    """
    Calls Qt's 'QSGContext *QSGThreadedRenderLoop::sceneGraphContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#sceneGraphContext

    Returns
    -------

    Optional[QSGContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGContext *QSGThreadedRenderLoop::sceneGraphContext() const
    ritual = 'ritual_ZNK21QSGThreadedRenderLoop17sceneGraphContextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGThreadedRenderLoop17sceneGraphContextEv'
    address = self.uglySide.call(ritual)
    from . import QSGContext
    return QSGContext._cuteAt(address)

  @overload(QSGContext)
  @overload(NoneType)
  def createRenderContext(
      self,
      sg: Optional[QSGContext],
  ) -> Optional[QSGRenderContext]:
    """
    Calls Qt's 'QSGRenderContext
    *QSGThreadedRenderLoop::createRenderContext(QSGContext *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#createRenderContext

    Parameters
    ----------

    sg : Optional[QSGContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderContext
    #      *QSGThreadedRenderLoop::createRenderContext(QSGContext *a0) const
    ritual = (
        'ritual_ZNK21QSGThreadedRenderLoop19createRenderContextEP10QSGConte'
        'xt')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QSGThreadedRenderLoop19createRenderContextEP10QS'
          'GContext')
    address = self.uglySide.call(ritual, self._addressOf(sg))
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  def animationDriver(self) -> Optional[QAnimationDriver]:
    """
    Calls Qt's 'QAnimationDriver *QSGThreadedRenderLoop::animationDriver()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#animationDriver

    Returns
    -------

    Optional[QAnimationDriver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationDriver *QSGThreadedRenderLoop::animationDriver() const
    ritual = 'ritual_ZNK21QSGThreadedRenderLoop15animationDriverEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGThreadedRenderLoop15animationDriverEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QAnimationDriver
    return QAnimationDriver._cuteAt(address)

  def interleaveIncubation(self) -> bool:
    """
    Calls Qt's 'bool QSGThreadedRenderLoop::interleaveIncubation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#interleaveIncubation
    """
    #  bool QSGThreadedRenderLoop::interleaveIncubation() const
    ritual = 'ritual_ZNK21QSGThreadedRenderLoop20interleaveIncubationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QSGThreadedRenderLoop20interleaveIncubationEv')
    return self.uglySide.call(ritual)

  def anyoneShowing(self) -> bool:
    """
    Calls Qt's 'bool QSGThreadedRenderLoop::anyoneShowing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#anyoneShowing
    """
    #  bool QSGThreadedRenderLoop::anyoneShowing() const
    return self.uglySide.call(
        'ritual_ZNK21QSGThreadedRenderLoop13anyoneShowingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sg.SET
  def _setSg(self, value: QSGContext) -> None:
    """
    Writes Qt's data member 'QSGContext * QSGThreadedRenderLoop::sg'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGContext
    if not isinstance(value, (QSGContext, NoneType)):
      raise TypeException('sg', value, QSGContext, NoneType)
    #  writes the data member QSGContext * QSGThreadedRenderLoop::sg
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop2sg', self._addressOf(value),
    )

  @pendingRenderContexts.SET
  def _setPendingRenderContexts(self, value: QSet[QSGRenderContext]) -> None:
    """
    Writes Qt's data member 'QSet<QSGRenderContext *>
    QSGThreadedRenderLoop::pendingRenderContexts'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if isinstance(value, (list, tuple)):
      value = QSet[QSGRenderContext](value)
    if not isinstance(value, QSet[QSGRenderContext]):
      raise TypeException(
          'pendingRenderContexts', value, QSet[QSGRenderContext])
    #  writes the data member QSet<QSGRenderContext *>
    #      QSGThreadedRenderLoop::pendingRenderContexts
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop21pendingRenderContexts',
        self._valueOf(value),
    )

  @m_animation_driver.SET
  def _setM_animation_driver(self, value: QAnimationDriver) -> None:
    """
    Writes Qt's data member 'QAnimationDriver *
    QSGThreadedRenderLoop::m_animation_driver'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QAnimationDriver
    if not isinstance(value, (QAnimationDriver, NoneType)):
      raise TypeException(
          'm_animation_driver', value, QAnimationDriver, NoneType)
    #  writes the data member QAnimationDriver *
    #      QSGThreadedRenderLoop::m_animation_driver
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop18m_animation_driver',
        self._addressOf(value),
    )

  @m_windows.SET
  def _setM_windows(self, value: QList[Window]) -> None:
    """
    Writes Qt's data member 'QList<QSGThreadedRenderLoop::Window>
    QSGThreadedRenderLoop::m_windows'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGThreadedRenderLoop.Window](value)
    if not isinstance(value, QList[QSGThreadedRenderLoop.Window]):
      raise TypeException(
          'm_windows', value, QList[QSGThreadedRenderLoop.Window])
    #  writes the data member QList<Window> QSGThreadedRenderLoop::m_windows
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop9m_windows', self._valueOf(value),
    )

  @m_animation_timer.SET
  def _setM_animation_timer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGThreadedRenderLoop::m_animation_timer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_animation_timer', value, int)
    #  writes the data member int QSGThreadedRenderLoop::m_animation_timer
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop17m_animation_timer', value,
    )

  @m_lockedForSync.SET
  def _setM_lockedForSync(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGThreadedRenderLoop::m_lockedForSync'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lockedForSync', value, bool)
    #  writes the data member bool QSGThreadedRenderLoop::m_lockedForSync
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop15m_lockedForSync', value,
    )

  @m_inPolish.SET
  def _setM_inPolish(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGThreadedRenderLoop::m_inPolish'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_inPolish', value, bool)
    #  writes the data member bool QSGThreadedRenderLoop::m_inPolish
    self.uglySide.call(
        'ritual_set_21QSGThreadedRenderLoop10m_inPolish', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGThreadedRenderLoop::QSGThreadedRenderLoop()': leans on
    'QSGThreadedRenderLoop::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSGThreadedRenderLoop.__init__' has no cute function yet. Qt's "
        "'QSGThreadedRenderLoop::QSGThreadedRenderLoop()': leans on "
        "'QSGThreadedRenderLoop::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QQuickWindow)
  @overload(NoneType)
  def show(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::show(QQuickWindow *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#show

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::show(QQuickWindow *a0)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop4showEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop4showEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def hide(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::hide(QQuickWindow *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#hide

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::hide(QQuickWindow *a0)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop4hideEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop4hideEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def resize(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::resize(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#resize

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::resize(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop6resizeEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop6resizeEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def windowDestroyed(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::windowDestroyed(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#windowDestroyed

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::windowDestroyed(QQuickWindow *window)
    ritual = (
        'ritual_ZN21QSGThreadedRenderLoop15windowDestroyedEP12QQuickWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGThreadedRenderLoop15windowDestroyedEP12QQuickW'
          'indow')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def exposureChanged(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::exposureChanged(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#exposureChanged

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::exposureChanged(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop15exposureChangedEP12QQuickWindow',
        self._addressOf(window),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def grab(self, window: Optional[QQuickWindow]) -> QImage:
    """
    Calls Qt's 'QImage QSGThreadedRenderLoop::grab(QQuickWindow *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#grab

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGThreadedRenderLoop::grab(QQuickWindow *a0)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop4grabEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop4grabEP12QQuickWindow'
    address = self.uglySide.call(ritual, self._addressOf(window))
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QQuickWindow)
  @overload(NoneType)
  def update(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::update(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#update

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::update(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop6updateEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop6updateEP12QQuickWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def maybeUpdate(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::maybeUpdate(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#maybeUpdate

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::maybeUpdate(QQuickWindow *window)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop11maybeUpdateEP12QQuickWindow'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGThreadedRenderLoop11maybeUpdateEP12QQuickWindo'
          'w')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleUpdateRequest(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::handleUpdateRequest(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#handleUpdateRequest

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::handleUpdateRequest(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop19handleUpdateRequestEP12QQuickWin'
        'dow',
        self._addressOf(window),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def releaseResources(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::releaseResources(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#releaseResources

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::releaseResources(QQuickWindow *window)
    ritual = (
        'ritual_ZN21QSGThreadedRenderLoop16releaseResourcesEP12QQuickWindow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGThreadedRenderLoop16releaseResourcesEP12QQuick'
          'Window')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QSGThreadedRenderLoop::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGThreadedRenderLoop::event(QEvent *a0)
    ritual = 'ritual_ZN21QSGThreadedRenderLoop5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGThreadedRenderLoop5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QQuickWindow, QRunnable)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QRunnable)
  @overload(NoneType, NoneType)
  def postJob(
      self,
      window: Optional[QQuickWindow],
      job: Optional[QRunnable],
  ) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::postJob(QQuickWindow *window,
    QRunnable *job)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#postJob

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    job : Optional[QRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::postJob(QQuickWindow *window, QRunnable
    #      *job)
    ritual = (
        'ritual_ZN21QSGThreadedRenderLoop7postJobEP12QQuickWindowP9QRunnabl'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGThreadedRenderLoop7postJobEP12QQuickWindowP9QR'
          'unnable')
    self.uglySide.call(
        ritual, self._addressOf(window), self._addressOf(job, 'QRunnable'),
    )

  def animationStarted(self) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::animationStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#animationStarted
    """
    #  void QSGThreadedRenderLoop::animationStarted()
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop16animationStartedEv',
    )

  def animationStopped(self) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::animationStopped()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#animationStopped
    """
    #  void QSGThreadedRenderLoop::animationStopped()
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop16animationStoppedEv',
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def windowFor(self, window: Optional[QQuickWindow]) -> Optional[Window]:
    """
    Calls Qt's 'Window *QSGThreadedRenderLoop::windowFor(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#windowFor

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Window]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Window *QSGThreadedRenderLoop::windowFor(QQuickWindow *window)
    address = self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop9windowForEP12QQuickWindow',
        self._addressOf(window),
    )
    return QSGThreadedRenderLoop.Window._cuteAt(address)

  def startOrStopAnimationTimer(self) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::startOrStopAnimationTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html
    """
    #  void QSGThreadedRenderLoop::startOrStopAnimationTimer()
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop25startOrStopAnimationTimerEv',
    )

  @overload(Window)
  @overload(NoneType)
  def postUpdateRequest(self, w: Optional[Window]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::postUpdateRequest(Window *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#postUpdateRequest

    Parameters
    ----------

    w : Optional[Window]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::postUpdateRequest(Window *w)
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop17postUpdateRequestEPNS_6WindowE',
        self._addressOf(w),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def releaseSwapchain(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QSGThreadedRenderLoop::releaseSwapchain(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#releaseSwapchain

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGThreadedRenderLoop::releaseSwapchain(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN21QSGThreadedRenderLoop16releaseSwapchainEP12QQuickWindow',
        self._addressOf(window),
    )

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(
      self,
      watched: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QSGThreadedRenderLoop::eventFilter(QObject *watched,
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgthreadedrenderloop.html#eventFilter

    Parameters
    ----------

    watched : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGThreadedRenderLoop::eventFilter(QObject *watched, QEvent
    #      *event)
    ritual = (
        'ritual_ZN21QSGThreadedRenderLoop11eventFilterEP7QObjectP6QEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGThreadedRenderLoop11eventFilterEP7QObjectP6QEv'
          'ent')
    return self.uglySide.call(
        ritual, self._addressOf(watched, 'QObject'), self._addressOf(event),
    )

  @staticmethod
  def handleExposure(*__, **_) -> Never:
    """
    Qt's 'void QSGThreadedRenderLoop::handleExposure(QQuickWindow *w)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: cannot initialize object parameter of type 'const
    QThread' with an expression of type 'QSGRenderThread'.
    """
    raise NotImplementedError(
        "'QSGThreadedRenderLoop.handleExposure' has no cute function yet. "
        "Qt's 'void QSGThreadedRenderLoop::handleExposure(QQuickWindow "
        "*w)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: cannot initialize object "
        "parameter of type 'const QThread' with an expression of type "
        "'QSGRenderThread'.")

  @staticmethod
  def handleObscurity(*__, **_) -> Never:
    """
    Qt's 'void QSGThreadedRenderLoop::handleObscurity(Window *w)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: cannot initialize object parameter of type 'const
    QThread' with an expression of type 'QSGRenderThread'.
    """
    raise NotImplementedError(
        "'QSGThreadedRenderLoop.handleObscurity' has no cute function yet. "
        "Qt's 'void QSGThreadedRenderLoop::handleObscurity(Window *w)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: cannot initialize object "
        "parameter of type 'const QThread' with an expression of type "
        "'QSGRenderThread'.")

  @staticmethod
  def polishAndSync(*__, **_) -> Never:
    """
    Qt's 'void QSGThreadedRenderLoop::polishAndSync(Window *w, bool
    inExpose)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QSG_polishAndSync'.
    """
    raise NotImplementedError(
        "'QSGThreadedRenderLoop.polishAndSync' has no cute function yet. "
        "Qt's 'void QSGThreadedRenderLoop::polishAndSync(Window *w, bool "
        "inExpose)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QSG_polishAndSync'.")
