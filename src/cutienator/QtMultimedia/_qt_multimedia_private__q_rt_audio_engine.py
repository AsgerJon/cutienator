"""
QtMultimediaPrivate::QRtAudioEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QRtAudioEngine to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QAudio, QtMultimediaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QAudioSink

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRtAudioEngine(QObject):
  """
  The cute side of Qt's QtMultimediaPrivate::QRtAudioEngine: a plain Python
  object standing in front of one C++ QtMultimediaPrivate::QRtAudioEngine.

  It is built on the cute 'QObject', as Qt's
  QtMultimediaPrivate::QRtAudioEngine is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QRtAudioEngine that has a
  ritual and that Python can call so far, 10 names in all: 'metaObject',
  'tr', 'play', 'audioSink', 'audioState', 'stateChanged',
  'runNonRtNotifications', 'runNonRtNotification', 'sendPendingRtCommands',
  'sendPendingAppNotifications'. None can be made from Python: one comes out
  of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtMultimediaPrivate::QRtAudioEngine::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtMultimediaPrivate::QRtAudioEngine::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtMultimediaPrivate::QRtAudioEngine::QRtAudioEngine(const
    QAudioDevice &a0, const QAudioFormat &a1,
    std::optional<AudioEndpointRole> a2, std::optional<NativePeriodFrames>
    nativePeriodFrames)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'QtMultimediaPrivate::QRtAudioEngine::~QRtAudioEngine()': the
    destructor: Python never removes a C++
    QtMultimediaPrivate::QRtAudioEngine.
  - Qt's 'void QtMultimediaPrivate::QRtAudioEngine::stop(const SharedVoice
    &a0)': names 'QtMultimediaPrivate::QRtAudioEngine::SharedVoice', which
    has no cute class yet.
  - Qt's 'std::unique_ptr<pmr::memory_resource>
    &QtMultimediaPrivate::QRtAudioEngine::rtMemoryResource()': gives
    'std::unique_ptr<QtMultimediaPrivate::pmr::memory_resource>', which has
    no cute class yet.
  - Qt's 'const std::set<SharedVoice, QRtAudioEngineVoiceCompare>
    &QtMultimediaPrivate::QRtAudioEngine::voices() const': gives
    'std::set<QtMultimediaPrivate::QRtAudioEngine::SharedVoice,
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no cute
    class yet.
  - Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::sendAppToRtCommand(RtCommand cmd)':
    takes a type Python has no way to hand over yet.
  - Qt's 'bool
    QtMultimediaPrivate::QRtAudioEngine::sendRtToAppNotification(Notification
    cmd)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  19 of the 39 functions Qt declares: 7 the compiler refuses its ritual as it
  would be written here; 4 forbidden; 4 takes or gives a number that is not
  equally wide on every system; 2 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QRtAudioEngine is created at the first use,
    not by 'QtMultimediaPrivate::QRtAudioEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtMultimediaPrivate::QRtAudioEngine.
  - Qt tells when it has removed the C++ QtMultimediaPrivate::QRtAudioEngine.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtMultimediaPrivate::QRtAudioEngine that has no cute
    function yet, '__init__', 'allocateVoiceId', 'audioCallback',
    'cleanupRetiredVoices', 'rtMemoryResource', 'runRtCommand',
    'runRtCommands', 'sendAppToRtCommand', 'sendRtToAppNotification', 'stop',
    'visitVoiceRt', 'voiceFinished', 'voices', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QtMultimediaPrivate::QRtAudioEngine, each a
  #  class in here as in C++.

  class PlayCommand(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtMultimediaPrivate::QRtAudioEngine::PlayCommand: a
    plain Python object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::PlayCommand.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::PlayCommand around as a
    copy, so every C++ QtMultimediaPrivate::QRtAudioEngine::PlayCommand
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtMultimediaPrivate::QRtAudioEngine::PlayCommand yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QtMultimediaPrivate::QRtAudioEngine::PlayCommand that Python can
    read are attributes, 1 in all: 'voice'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QtMultimediaPrivate::QRtAudioEngine::PlayCommand::~PlayCommand()': the
      destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand by it, and has no
      other use for it.
    - Qt's 'writes the data member SharedVoice
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand::voice': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::PlayCommand is created at
      the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::PlayCommand(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtMultimediaPrivate::QRtAudioEngine::PlayCommand
      back gives a copy the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::PlayCommand'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::PlayCommand()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::PlayCommand behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11PlayCommandD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QtMultimediaPrivate::QRtAudioEngine::PlayCommand, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    voice = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @voice.GET
    def _getVoice(self) -> Optional[QtMultimediaPrivate.QRtAudioEngineVoice]:
      """
      Reads Qt's data member
      'QtMultimediaPrivate::QRtAudioEngine::SharedVoice
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand::voice'.
      """
      #  reads the data member SharedVoice
      #      QtMultimediaPrivate::QRtAudioEngine::PlayCommand::voice
      address = self.uglySide.call(
          'ritual_get_19QtMultimediaPrivate14QRtAudioEngine11PlayCommand5vo'
          'ice',
      )
      return QtMultimediaPrivate.QRtAudioEngineVoice._cuteShared(
          address,
          'QtMultimedia',
          (
              'QtMultimediaPrivate_QRtAudioEngine_PlayCommand__ssp_QtMulti'
              'mediaPrivate_QRtAudioEngineVoice'))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PlayCommand:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::PlayCommand made by
      Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand of its own, which
      Python owns, holding what this one holds.
      """
      return QRtAudioEngine.PlayCommand(self)

    def __deepcopy__(self, memo: dict) -> PlayCommand:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::PlayCommand whole."""
      return QRtAudioEngine.PlayCommand(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::PlayCommand::PlayCommand()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-playcommand.html
      """
      #  QtMultimediaPrivate::QRtAudioEngine::PlayCommand::PlayCommand()
      self._noteCreation(
          QRtAudioEngine.PlayCommand, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11PlayCommandC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.PlayCommand) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::PlayCommand::PlayCommand(const
      QtMultimediaPrivate::QRtAudioEngine::PlayCommand &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-playcommand.html

      Parameters
      ----------

      other : QRtAudioEngine.PlayCommand
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::PlayCommand, which stays
        Python's own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::PlayCommand::PlayCommand(const
      #      QtMultimediaPrivate::QRtAudioEngine::PlayCommand &other)
      self._noteCreation(
          QRtAudioEngine.PlayCommand, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11PlayCommandC'
              '1ERKS1_',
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

  class StopCommand(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtMultimediaPrivate::QRtAudioEngine::StopCommand: a
    plain Python object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::StopCommand.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::StopCommand around as a
    copy, so every C++ QtMultimediaPrivate::QRtAudioEngine::StopCommand
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtMultimediaPrivate::QRtAudioEngine::StopCommand yet.
    It can be made from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QtMultimediaPrivate::QRtAudioEngine::StopCommand::~StopCommand()': the
      destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::StopCommand by it, and has no
      other use for it.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::StopCommand is created at
      the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::StopCommand(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtMultimediaPrivate::QRtAudioEngine::StopCommand
      back gives a copy the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::StopCommand.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::StopCommand'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::StopCommand()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::StopCommand behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11StopCommandD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StopCommand:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::StopCommand made by
      Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::StopCommand of its own, which
      Python owns, holding what this one holds.
      """
      return QRtAudioEngine.StopCommand(self)

    def __deepcopy__(self, memo: dict) -> StopCommand:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::StopCommand whole."""
      return QRtAudioEngine.StopCommand(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.StopCommand) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::StopCommand::StopCommand(const
      QtMultimediaPrivate::QRtAudioEngine::StopCommand &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-stopcommand.html

      Parameters
      ----------

      other : QRtAudioEngine.StopCommand
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::StopCommand, which stays
        Python's own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::StopCommand::StopCommand(const
      #      QtMultimediaPrivate::QRtAudioEngine::StopCommand &other)
      self._noteCreation(
          QRtAudioEngine.StopCommand, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine11StopCommandC'
              '1ERKS1_',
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

  class StopNotification(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QtMultimediaPrivate::QRtAudioEngine::StopNotification: a plain Python
    object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::StopNotification.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::StopNotification around
    as a copy, so every C++
    QtMultimediaPrivate::QRtAudioEngine::StopNotification behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtMultimediaPrivate::QRtAudioEngine::StopNotification
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QtMultimediaPrivate::QRtAudioEngine::StopNotification
    that Python can read are attributes, 1 in all: 'voice'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtMultimediaPrivate::QRtAudioEngine::StopNotification::
      ~StopNotification()': the destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::StopNotification by it, and has no
      other use for it.
    - Qt's 'writes the data member SharedVoice
      QtMultimediaPrivate::QRtAudioEngine::StopNotification::voice': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::StopNotification is
      created at the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::StopNotification(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QtMultimediaPrivate::QRtAudioEngine::StopNotification back gives a copy
      the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::StopNotification.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::StopNotification'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::StopNotification()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::StopNotification behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine16StopNotificationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QtMultimediaPrivate::QRtAudioEngine::StopNotification, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    voice = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @voice.GET
    def _getVoice(self) -> Optional[QtMultimediaPrivate.QRtAudioEngineVoice]:
      """
      Reads Qt's data member
      'QtMultimediaPrivate::QRtAudioEngine::SharedVoice
      QtMultimediaPrivate::QRtAudioEngine::StopNotification::voice'.
      """
      #  reads the data member SharedVoice
      #      QtMultimediaPrivate::QRtAudioEngine::StopNotification::voice
      address = self.uglySide.call(
          'ritual_get_19QtMultimediaPrivate14QRtAudioEngine16StopNotificati'
          'on5voice',
      )
      return QtMultimediaPrivate.QRtAudioEngineVoice._cuteShared(
          address,
          'QtMultimedia',
          (
              'QtMultimediaPrivate_QRtAudioEngine_StopNotification__ssp_Qt'
              'MultimediaPrivate_QRtAudioEngineVoice'))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StopNotification:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::StopNotification made
      by Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::StopNotification of its own, which
      Python owns, holding what this one holds.
      """
      return QRtAudioEngine.StopNotification(self)

    def __deepcopy__(self, memo: dict) -> StopNotification:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::StopNotification whole."""
      return QRtAudioEngine.StopNotification(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::StopNotification::
      StopNotification()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-stopnotification.html
      """
      #  QtMultimediaPrivate::QRtAudioEngine::StopNotification::
      #      StopNotification()
      self._noteCreation(
          QRtAudioEngine.StopNotification, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine16StopNotifica'
              'tionC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.StopNotification) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::StopNotification::
      StopNotification(const
      QtMultimediaPrivate::QRtAudioEngine::StopNotification &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-stopnotification.html

      Parameters
      ----------

      other : QRtAudioEngine.StopNotification
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::StopNotification, which stays
        Python's own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::StopNotification::
      #      StopNotification(const
      #      QtMultimediaPrivate::QRtAudioEngine::StopNotification &other)
      self._noteCreation(
          QRtAudioEngine.StopNotification, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine16StopNotifica'
              'tionC1ERKS1_',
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

  class VisitCommand(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtMultimediaPrivate::QRtAudioEngine::VisitCommand:
    a plain Python object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::VisitCommand.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::VisitCommand around as a
    copy, so every C++ QtMultimediaPrivate::QRtAudioEngine::VisitCommand
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtMultimediaPrivate::QRtAudioEngine::VisitCommand
    yet. It can be made from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QtMultimediaPrivate::QRtAudioEngine::VisitCommand::~VisitCommand()':
      the destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::VisitCommand by it, and has no
      other use for it.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::VisitCommand is created at
      the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::VisitCommand(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtMultimediaPrivate::QRtAudioEngine::VisitCommand
      back gives a copy the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::VisitCommand.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::VisitCommand'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::VisitCommand()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::VisitCommand behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine12VisitCommandD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VisitCommand:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::VisitCommand made by
      Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::VisitCommand of its own, which
      Python owns, holding what this one holds.
      """
      return QRtAudioEngine.VisitCommand(self)

    def __deepcopy__(self, memo: dict) -> VisitCommand:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::VisitCommand whole."""
      return QRtAudioEngine.VisitCommand(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.VisitCommand) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::VisitCommand::VisitCommand(const
      QtMultimediaPrivate::QRtAudioEngine::VisitCommand &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-visitcommand.html

      Parameters
      ----------

      other : QRtAudioEngine.VisitCommand
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::VisitCommand, which stays
        Python's own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::VisitCommand::VisitCommand(
      #      const QtMultimediaPrivate::QRtAudioEngine::VisitCommand &other)
      self._noteCreation(
          QRtAudioEngine.VisitCommand, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine12VisitCommand'
              'C1ERKS1_',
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

  class VisitCommandTrivial(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial: a plain Python
    object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial
    around as a copy, so every C++
    QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial yet. It can be
    made from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial::
      ~VisitCommandTrivial()': the destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial by it, and has
      no other use for it.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial is
      created at the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial back gives a
      copy the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine19VisitCommandTrivialD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VisitCommandTrivial:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial
      made by Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial of its own,
      which Python owns, holding what this one holds.
      """
      return QRtAudioEngine.VisitCommandTrivial(self)

    def __deepcopy__(self, memo: dict) -> VisitCommandTrivial:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial whole."""
      return QRtAudioEngine.VisitCommandTrivial(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.VisitCommandTrivial) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial::
      VisitCommandTrivial(const
      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-visitcommandtrivial.html

      Parameters
      ----------

      other : QRtAudioEngine.VisitCommandTrivial
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial, which stays
        Python's own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial::
      #      VisitCommandTrivial(const
      #      QtMultimediaPrivate::QRtAudioEngine::VisitCommandTrivial &other)
      self._noteCreation(
          QRtAudioEngine.VisitCommandTrivial, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine19VisitCommand'
              'TrivialC1ERKS1_',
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

  class VisitReply(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtMultimediaPrivate::QRtAudioEngine::VisitReply: a
    plain Python object standing in front of one C++
    QtMultimediaPrivate::QRtAudioEngine::VisitReply.

    C++ hands a QtMultimediaPrivate::QRtAudioEngine::VisitReply around as a
    copy, so every C++ QtMultimediaPrivate::QRtAudioEngine::VisitReply behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtMultimediaPrivate::QRtAudioEngine::VisitReply yet.
    It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtMultimediaPrivate::QRtAudioEngine::VisitReply::~VisitReply()':
      the destructor: Python removes its C++
      QtMultimediaPrivate::QRtAudioEngine::VisitReply by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QtMultimediaPrivate::QRtAudioEngine::VisitReply is created at
      the first use, not by
      'QtMultimediaPrivate::QRtAudioEngine::VisitReply(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtMultimediaPrivate::QRtAudioEngine::VisitReply
      back gives a copy the ritual made for Python, in a new cute
      QtMultimediaPrivate::QRtAudioEngine::VisitReply.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine::VisitReply'

    #  Qt's '~QtMultimediaPrivate::QRtAudioEngine::VisitReply()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QtMultimediaPrivate::QRtAudioEngine::VisitReply behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine10VisitReplyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VisitReply:
      """
      Gives a new QtMultimediaPrivate::QRtAudioEngine::VisitReply made by
      Qt's copy constructor: a C++
      QtMultimediaPrivate::QRtAudioEngine::VisitReply of its own, which
      Python owns, holding what this one holds.
      """
      return QRtAudioEngine.VisitReply(self)

    def __deepcopy__(self, memo: dict) -> VisitReply:
      """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngine::VisitReply whole."""
      return QRtAudioEngine.VisitReply(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::VisitReply::VisitReply()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-visitreply.html
      """
      #  QtMultimediaPrivate::QRtAudioEngine::VisitReply::VisitReply()
      self._noteCreation(QRtAudioEngine.VisitReply, lambda: Rituals.callFrom(
          'QtMultimedia',
          'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine10VisitReplyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRtAudioEngine.VisitReply) -> None:
      """
      Notes what was given, for Qt's
      'QtMultimediaPrivate::QRtAudioEngine::VisitReply::VisitReply(const
      QtMultimediaPrivate::QRtAudioEngine::VisitReply &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine-visitreply.html

      Parameters
      ----------

      other : QRtAudioEngine.VisitReply
        Passed on as a value: Qt reads the C++
        QtMultimediaPrivate::QRtAudioEngine::VisitReply, which stays Python's
        own.
      """
      #  QtMultimediaPrivate::QRtAudioEngine::VisitReply::VisitReply(const
      #      QtMultimediaPrivate::QRtAudioEngine::VisitReply &other)
      self._noteCreation(QRtAudioEngine.VisitReply, lambda: Rituals.callFrom(
          'QtMultimedia',
          'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine10VisitReplyC1ERKS'
          '1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QtMultimediaPrivate::QRtAudioEngine::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtMultimediaPrivate::QRtAudioEngine::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngine'
  #  The signals Qt declares in QtMultimediaPrivate::QRtAudioEngine, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('stateChanged', 'voiceFinished')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtMultimediaPrivate::QRtAudioEngine::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtMultimediaPrivate::QRtAudioEngine::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate14QRtAudioEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def audioState(self) -> QAudio.State:
    """
    Calls Qt's 'QtAudio::State
    QtMultimediaPrivate::QRtAudioEngine::audioState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html#audioState

    Returns
    -------

    QAudio.State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAudio.State(number)'
      gives.
    """
    #  QtAudio::State QtMultimediaPrivate::QRtAudioEngine::audioState() const
    return QAudio.State(self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate14QRtAudioEngine10audioStateEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Qt's 'QtMultimediaPrivate::QRtAudioEngine::QRtAudioEngine(const
    QAudioDevice &a0, const QAudioFormat &a1,
    std::optional<AudioEndpointRole> a2, std::optional<NativePeriodFrames>
    nativePeriodFrames)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.__init__' has no cute function "
        "yet. Qt's "
        "'QtMultimediaPrivate::QRtAudioEngine::QRtAudioEngine(const "
        "QAudioDevice &a0, const QAudioFormat &a1, "
        "std::optional<AudioEndpointRole> a2, "
        "std::optional<NativePeriodFrames> nativePeriodFrames)': names the "
        "enum 'QtMultimediaPrivate::NativePeriodFrames', whose class cannot "
        "be named here.")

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

  @overload(WAIT['QtMultimediaPrivate.QRtAudioEngineVoice'])
  @overload(NoneType)
  def play(
      self,
      voice: Optional[QtMultimediaPrivate.QRtAudioEngineVoice],
  ) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QRtAudioEngine::play(SharedVoice
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html#play

    Parameters
    ----------

    voice : Optional[QtMultimediaPrivate.QRtAudioEngineVoice]
      Passed on as a
      std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::play(SharedVoice a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine4playESt10shared_ptr'
        'INS_19QRtAudioEngineVoiceEE',
        self._sharedOf(voice, 'QtMultimedia',
        'QtMultimediaPrivate_QRtAudioEngine__ssp_QtMultimediaPrivate_QRtAudioEngineVoice'),
    )

  def audioSink(self) -> Optional[QAudioSink]:
    """
    Calls Qt's 'QAudioSink
    &QtMultimediaPrivate::QRtAudioEngine::audioSink()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html#audioSink

    Returns
    -------

    Optional[QAudioSink]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QAudioSink &QtMultimediaPrivate::QRtAudioEngine::audioSink()
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine9audioSinkEv',
    )
    from . import QAudioSink
    return QAudioSink._cuteAt(address)

  @overload(QAudio.State)
  def stateChanged(self, a0: QAudio.State) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::stateChanged(QtAudio::State a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html

    Parameters
    ----------

    a0 : QAudio.State
      Passed on as its number.
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::stateChanged(QtAudio::State
    #      a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine12stateChangedEN6QAu'
        'dio5StateE',
        a0.value,
    )

  def runNonRtNotifications(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::runNonRtNotifications()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::runNonRtNotifications()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine21runNonRtNotificati'
        'onsEv',
    )

  @overload(StopNotification)
  def runNonRtNotification(self, notification: StopNotification) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::runNonRtNotification(
    StopNotification a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html

    Parameters
    ----------

    notification : StopNotification
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QRtAudioEngine::StopNotification, which stays
      Python's own.
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::runNonRtNotification(
    #      StopNotification a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine20runNonRtNotificati'
        'onENS0_16StopNotificationE',
        self._valueOf(notification),
    )

  @overload(VisitReply)
  def runNonRtNotification(self, notification: VisitReply) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::runNonRtNotification(VisitReply
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html

    Parameters
    ----------

    notification : VisitReply
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QRtAudioEngine::VisitReply, which stays Python's
      own.
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::runNonRtNotification(
    #      VisitReply a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine20runNonRtNotificati'
        'onENS0_10VisitReplyE',
        self._valueOf(notification),
    )

  def sendPendingRtCommands(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::sendPendingRtCommands()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html
    """
    #  void QtMultimediaPrivate::QRtAudioEngine::sendPendingRtCommands()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine21sendPendingRtComma'
        'ndsEv',
    )

  def sendPendingAppNotifications(self) -> bool:
    """
    Calls Qt's 'bool
    QtMultimediaPrivate::QRtAudioEngine::sendPendingAppNotifications()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioengine.html
    """
    #  bool
    #      QtMultimediaPrivate::QRtAudioEngine::sendPendingAppNotifications()
    return self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate14QRtAudioEngine27sendPendingAppNoti'
        'ficationsEv',
    )

  @staticmethod
  def allocateVoiceId(*__, **_) -> Never:
    """
    Qt's 'VoiceId QtMultimediaPrivate::QRtAudioEngine::allocateVoiceId()':
    takes or gives a number that is not equally wide on every system:
    QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.allocateVoiceId' has no cute "
        "function yet. Qt's 'VoiceId "
        "QtMultimediaPrivate::QRtAudioEngine::allocateVoiceId()': takes or "
        "gives a number that is not equally wide on every system: "
        "QtMultimediaPrivate::VoiceId.")

  @staticmethod
  def audioCallback(*__, **_) -> Never:
    """
    Qt's 'void (QSpan<float>) noexcept __attribute__
    QtMultimediaPrivate::QRtAudioEngine::audioCallback(QSpan<float> a0)': the
    compiler refuses its ritual as it would be written here: template
    specialization requires 'template<>'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.audioCallback' has no cute "
        "function yet. Qt's 'void (QSpan<float>) noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::audioCallback(QSpan<float> "
        "a0)': the compiler refuses its ritual as it would be written here: "
        "template specialization requires 'template<>'.")

  @staticmethod
  def cleanupRetiredVoices(*__, **_) -> Never:
    """
    Qt's 'void () noexcept __attribute__
    QtMultimediaPrivate::QRtAudioEngine::cleanupRetiredVoices()': the
    compiler refuses its ritual as it would be written here: expected
    unqualified-id.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.cleanupRetiredVoices' has no "
        "cute function yet. Qt's 'void () noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::cleanupRetiredVoices()': the "
        "compiler refuses its ritual as it would be written here: expected "
        "unqualified-id.")

  @staticmethod
  def rtMemoryResource(*__, **_) -> Never:
    """
    Qt's 'std::unique_ptr<pmr::memory_resource>
    &QtMultimediaPrivate::QRtAudioEngine::rtMemoryResource()': gives
    'std::unique_ptr<QtMultimediaPrivate::pmr::memory_resource>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.rtMemoryResource' has no cute "
        "function yet. Qt's 'std::unique_ptr<pmr::memory_resource> "
        "&QtMultimediaPrivate::QRtAudioEngine::rtMemoryResource()': gives "
        "'std::unique_ptr<QtMultimediaPrivate::pmr::memory_resource>', "
        "which has no cute class yet.")

  @staticmethod
  def runRtCommand(*__, **_) -> Never:
    """
    - Qt's 'void (PlayCommand) noexcept __attribute__
      QtMultimediaPrivate::QRtAudioEngine::runRtCommand(PlayCommand a0)': the
      compiler refuses its ritual as it would be written here: no member
      named 'PlayCommand' in 'QtMultimediaPrivate::QRtAudioEngine'.
    - Qt's 'void (StopCommand) noexcept __attribute__
      QtMultimediaPrivate::QRtAudioEngine::runRtCommand(StopCommand a0)': the
      compiler refuses its ritual as it would be written here: no member
      named 'StopCommand' in 'QtMultimediaPrivate::QRtAudioEngine'.
    - Qt's 'void (VisitCommand) noexcept __attribute__
      QtMultimediaPrivate::QRtAudioEngine::runRtCommand(VisitCommand a0)':
      the compiler refuses its ritual as it would be written here: no member
      named 'VisitCommand' in 'QtMultimediaPrivate::QRtAudioEngine'.
    - Qt's 'void (VisitCommandTrivial) noexcept __attribute__
      QtMultimediaPrivate::QRtAudioEngine::runRtCommand(VisitCommandTrivial
      a0)': the compiler refuses its ritual as it would be written here: no
      member named 'VisitCommandTrivial' in
      'QtMultimediaPrivate::QRtAudioEngine'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.runRtCommand' has no cute "
        "function yet. Qt's 'void (PlayCommand) noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::runRtCommand(PlayCommand "
        "a0)': the compiler refuses its ritual as it would be written here: "
        "no member named 'PlayCommand' in "
        "'QtMultimediaPrivate::QRtAudioEngine'. Qt's 'void (StopCommand) "
        "noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::runRtCommand(StopCommand "
        "a0)': the compiler refuses its ritual as it would be written here: "
        "no member named 'StopCommand' in "
        "'QtMultimediaPrivate::QRtAudioEngine'. Qt's 'void (VisitCommand) "
        "noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::runRtCommand(VisitCommand "
        "a0)': the compiler refuses its ritual as it would be written here: "
        "no member named 'VisitCommand' in "
        "'QtMultimediaPrivate::QRtAudioEngine'. Qt's 'void "
        "(VisitCommandTrivial) noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::runRtCommand(VisitCommandTrivi"
        "al a0)': the compiler refuses its ritual as it would be written "
        "here: no member named 'VisitCommandTrivial' in "
        "'QtMultimediaPrivate::QRtAudioEngine'.")

  @staticmethod
  def runRtCommands(*__, **_) -> Never:
    """
    Qt's 'void () noexcept __attribute__
    QtMultimediaPrivate::QRtAudioEngine::runRtCommands()': the compiler
    refuses its ritual as it would be written here: expected unqualified-id.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.runRtCommands' has no cute "
        "function yet. Qt's 'void () noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngine::runRtCommands()': the "
        "compiler refuses its ritual as it would be written here: expected "
        "unqualified-id.")

  @staticmethod
  def sendAppToRtCommand(*__, **_) -> Never:
    """
    Qt's 'void
    QtMultimediaPrivate::QRtAudioEngine::sendAppToRtCommand(RtCommand cmd)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.sendAppToRtCommand' has no "
        "cute function yet. Qt's 'void "
        "QtMultimediaPrivate::QRtAudioEngine::sendAppToRtCommand(RtCommand "
        "cmd)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def sendRtToAppNotification(*__, **_) -> Never:
    """
    Qt's 'bool
    QtMultimediaPrivate::QRtAudioEngine::sendRtToAppNotification(Notification
    cmd)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.sendRtToAppNotification' has "
        "no cute function yet. Qt's 'bool "
        "QtMultimediaPrivate::QRtAudioEngine::sendRtToAppNotification(Notifi"
        "cation cmd)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def stop(*__, **_) -> Never:
    """
    - Qt's 'void QtMultimediaPrivate::QRtAudioEngine::stop(const SharedVoice
      &a0)': names 'QtMultimediaPrivate::QRtAudioEngine::SharedVoice', which
      has no cute class yet.
    - Qt's 'void QtMultimediaPrivate::QRtAudioEngine::stop(VoiceId a0)':
      takes or gives a number that is not equally wide on every system:
      QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.stop' has no cute function "
        "yet. Qt's 'void QtMultimediaPrivate::QRtAudioEngine::stop(const "
        "SharedVoice &a0)': names "
        "'QtMultimediaPrivate::QRtAudioEngine::SharedVoice', which has no "
        "cute class yet. Qt's 'void "
        "QtMultimediaPrivate::QRtAudioEngine::stop(VoiceId a0)': takes or "
        "gives a number that is not equally wide on every system: "
        "QtMultimediaPrivate::VoiceId.")

  @staticmethod
  def visitVoiceRt(*__, **_) -> Never:
    """
    - Qt's 'QtMultimediaPrivate::QRtAudioEngine::visitVoiceRt': a template: a
      pattern and no single function.
    - Qt's 'void QtMultimediaPrivate::QRtAudioEngine::visitVoiceRt(VoiceId
      a0, RtVoiceVisitor a1, bool visitorIsTrivial)': takes or gives a number
      that is not equally wide on every system: QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.visitVoiceRt' has no cute "
        "function yet. Qt's "
        "'QtMultimediaPrivate::QRtAudioEngine::visitVoiceRt': a template: a "
        "pattern and no single function. Qt's 'void "
        "QtMultimediaPrivate::QRtAudioEngine::visitVoiceRt(VoiceId a0, "
        "RtVoiceVisitor a1, bool visitorIsTrivial)': takes or gives a "
        "number that is not equally wide on every system: "
        "QtMultimediaPrivate::VoiceId.")

  @staticmethod
  def voiceFinished(*__, **_) -> Never:
    """
    Qt's 'void QtMultimediaPrivate::QRtAudioEngine::voiceFinished(VoiceId
    a0)': takes or gives a number that is not equally wide on every system:
    QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.voiceFinished' has no cute "
        "function yet. Qt's 'void "
        "QtMultimediaPrivate::QRtAudioEngine::voiceFinished(VoiceId a0)': "
        "takes or gives a number that is not equally wide on every system: "
        "QtMultimediaPrivate::VoiceId.")

  @staticmethod
  def voices(*__, **_) -> Never:
    """
    Qt's 'const std::set<SharedVoice, QRtAudioEngineVoiceCompare>
    &QtMultimediaPrivate::QRtAudioEngine::voices() const': gives
    'std::set<QtMultimediaPrivate::QRtAudioEngine::SharedVoice,
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngine.voices' has no cute function "
        "yet. Qt's 'const std::set<SharedVoice, QRtAudioEngineVoiceCompare> "
        "&QtMultimediaPrivate::QRtAudioEngine::voices() const': gives "
        "'std::set<QtMultimediaPrivate::QRtAudioEngine::SharedVoice, "
        "QtMultimediaPrivate::QRtAudioEngineVoiceCompare>', which has no "
        "cute class yet.")
