"""
QAudioEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSpatialAudio/6.12.0/QtSpatialAudio/private/qaudioengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAudioEnginePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QAudioEngine, QSpatialAudioPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QVector3D
  from ..QtMultimedia import QAudioDevice
  from . import QAudioRoom, QSpatialAudioSoundPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioRoom = WAIT['QAudioRoom']
  QSpatialAudioSoundPrivate = WAIT['QSpatialAudioSoundPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioEnginePrivate(QObjectPrivate):
  """
  The cute side of Qt's QAudioEnginePrivate: a plain Python object standing
  in front of one C++ QAudioEnginePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAudioEnginePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioEnginePrivate that has a ritual and that
  Python can call so far, 22 names in all: 'q_func', 'get', 'sampleRate',
  'setDistanceScale', 'distanceScale', 'masterVolume', 'listenerPosition',
  'setOutputMode', 'outputMode', 'addRoom', 'removeRoom', 'currentRoom',
  'updateRoomEffects', 'start', 'stop', 'setPaused', 'isPaused',
  'setOutputDevice', 'outputDevice', 'addSound', 'removeSound',
  'setSoundPlaybackData'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QAudioEnginePrivate that Python can read are attributes, 6 in all:
  'm_masterVolume', 'm_sampleRate', 'm_distanceScale', 'm_position',
  'm_outputMode', 'm_currentRoom'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAudioEngine *QAudioEnginePrivate::q_func() const': takes in
    Python what 'QAudioEngine *QAudioEnginePrivate::q_func()' takes.
  - Qt's 'QAudioEnginePrivate::~QAudioEnginePrivate()': the destructor:
    Python never removes a C++ QAudioEnginePrivate.
  - Qt's 'SmallestRoomForListenerResult
    QAudioEnginePrivate::findSmallestRoomForListener(QSpan<QAudioRoom *>
    rooms) const': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QVector3D>
    QAudioEnginePrivate::m_position': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  7 of the 32 functions Qt declares: 6 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 the class
  is abstract, so C++ cannot make one, and the Cute++ class does not fill in
  every function it leaves open.

  What to expect
  --------------

  - The C++ QAudioEnginePrivate is created at the first use, not by
    'QAudioEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioEnginePrivate.
  - Each name of Qt's QAudioEnginePrivate that has no cute function yet,
    '__init__', 'findSmallestRoomForListener', 'roomEffectsEnabled',
    'setListenerPosition', 'setListenerRotation', 'setMasterVolume',
    'setRoomEffectsEnabled', 'updateRooms', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QAudioEnginePrivate, each a class in here
  #  as in C++.

  class SmallestRoomForListenerResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAudioEnginePrivate::SmallestRoomForListenerResult:
    a plain Python object standing in front of one C++
    QAudioEnginePrivate::SmallestRoomForListenerResult.

    C++ hands a QAudioEnginePrivate::SmallestRoomForListenerResult around as
    a copy, so every C++ QAudioEnginePrivate::SmallestRoomForListenerResult
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QAudioEnginePrivate::SmallestRoomForListenerResult
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QAudioEnginePrivate::SmallestRoomForListenerResult that
    Python can read are attributes, 2 in all: 'room', 'volume'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAudioEnginePrivate::SmallestRoomForListenerResult::
      ~SmallestRoomForListenerResult()': the destructor: Python removes its
      C++ QAudioEnginePrivate::SmallestRoomForListenerResult by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QAudioEnginePrivate::SmallestRoomForListenerResult is created
      at the first use, not by
      'QAudioEnginePrivate::SmallestRoomForListenerResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAudioEnginePrivate::SmallestRoomForListenerResult
      back gives a copy the ritual made for Python, in a new cute
      QAudioEnginePrivate::SmallestRoomForListenerResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAudioEnginePrivate::SmallestRoomForListenerResult'

    #  Qt's '~QAudioEnginePrivate::SmallestRoomForListenerResult()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QAudioEnginePrivate::SmallestRoomForListenerResult behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QAudioEnginePrivate29SmallestRoomForListenerResultD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QAudioEnginePrivate::SmallestRoomForListenerResult, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    room = Field()
    volume = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @room.GET
    def _getRoom(self) -> Optional[QAudioRoom]:
      """
      Reads Qt's data member 'QAudioRoom *
      QAudioEnginePrivate::SmallestRoomForListenerResult::room'.
      """
      #  reads the data member QAudioRoom *
      #      QAudioEnginePrivate::SmallestRoomForListenerResult::room
      address = self.uglySide.call(
          'ritual_get_19QAudioEnginePrivate29SmallestRoomForListenerResult4'
          'room',
      )
      from . import QAudioRoom
      return QAudioRoom._cuteAt(address)

    @volume.GET
    def _getVolume(self) -> float:
      """
      Reads Qt's data member 'float
      QAudioEnginePrivate::SmallestRoomForListenerResult::volume'.
      """
      #  reads the data member float
      #      QAudioEnginePrivate::SmallestRoomForListenerResult::volume
      return self.uglySide.call(
          'ritual_get_19QAudioEnginePrivate29SmallestRoomForListenerResult6'
          'volume',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @room.SET
    def _setRoom(self, value: QAudioRoom) -> None:
      """
      Writes Qt's data member 'QAudioRoom *
      QAudioEnginePrivate::SmallestRoomForListenerResult::room'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QAudioRoom
      if not isinstance(value, (QAudioRoom, NoneType)):
        raise TypeException('room', value, QAudioRoom, NoneType)
      #  writes the data member QAudioRoom *
      #      QAudioEnginePrivate::SmallestRoomForListenerResult::room
      self.uglySide.call(
          'ritual_set_19QAudioEnginePrivate29SmallestRoomForListenerResult4'
          'room',
          self._addressOf(value),
      )

    @volume.SET
    def _setVolume(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QAudioEnginePrivate::SmallestRoomForListenerResult::volume'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('volume', value, int, float)
      #  writes the data member float
      #      QAudioEnginePrivate::SmallestRoomForListenerResult::volume
      self.uglySide.call(
          'ritual_set_19QAudioEnginePrivate29SmallestRoomForListenerResult6'
          'volume',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SmallestRoomForListenerResult:
      """
      Gives a new QAudioEnginePrivate::SmallestRoomForListenerResult made by
      Qt's copy constructor: a C++
      QAudioEnginePrivate::SmallestRoomForListenerResult of its own, which
      Python owns, holding what this one holds.
      """
      return QAudioEnginePrivate.SmallestRoomForListenerResult(self)

    def __deepcopy__(self, memo: dict) -> SmallestRoomForListenerResult:
      """As '__copy__': C++ copies a QAudioEnginePrivate::SmallestRoomForListenerResult whole."""
      return QAudioEnginePrivate.SmallestRoomForListenerResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAudioEnginePrivate::SmallestRoomForListenerResult::
      SmallestRoomForListenerResult()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudioengineprivate-smallestroomforlistenerresult.html
      """
      #  QAudioEnginePrivate::SmallestRoomForListenerResult::
      #      SmallestRoomForListenerResult()
      self._noteCreation(
          QAudioEnginePrivate.SmallestRoomForListenerResult,
          lambda: Rituals.callFrom(
              'QtSpatialAudio',
              'ritual_ZN19QAudioEnginePrivate29SmallestRoomForListenerResul'
              'tC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QAudioEnginePrivate.SmallestRoomForListenerResult,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QAudioEnginePrivate::SmallestRoomForListenerResult::
      SmallestRoomForListenerResult(const
      QAudioEnginePrivate::SmallestRoomForListenerResult &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudioengineprivate-smallestroomforlistenerresult.html

      Parameters
      ----------

      other : QAudioEnginePrivate.SmallestRoomForListenerResult
        Passed on as a value: Qt reads the C++
        QAudioEnginePrivate::SmallestRoomForListenerResult, which stays
        Python's own.
      """
      #  QAudioEnginePrivate::SmallestRoomForListenerResult::
      #      SmallestRoomForListenerResult(const
      #      QAudioEnginePrivate::SmallestRoomForListenerResult &other)
      self._noteCreation(
          QAudioEnginePrivate.SmallestRoomForListenerResult,
          lambda: Rituals.callFrom(
              'QtSpatialAudio',
              'ritual_ZN19QAudioEnginePrivate29SmallestRoomForListenerResul'
              'tC1ERKS0_',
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
  @overload(QAudioEngine)
  @overload(NoneType)
  def get(engine: Optional[QAudioEngine]) -> Optional[QAudioEnginePrivate]:
    """
    Calls Qt's 'QAudioEnginePrivate *QAudioEnginePrivate::get(QAudioEngine
    *engine)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#get

    Parameters
    ----------

    engine : Optional[QAudioEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAudioEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAudioEnginePrivate *QAudioEnginePrivate::get(QAudioEngine *engine)
    address = Rituals.callFrom(
        'QtSpatialAudio',
        'ritual_ZN19QAudioEnginePrivate3getEP12QAudioEngine',
        CuteMixin._addressOf(engine),
    )
    return QAudioEnginePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioEnginePrivate'

  #  A C++ QAudioEnginePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioEnginePrivate'

  #  The functions Qt calls itself that QAudioEnginePrivate is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'setSoundPlaybackData': (
          'void '
          'QAudioEnginePrivate::setSoundPlaybackData(QSpatialAudioSoundPriv'
          'ate *, SharedPlaybackState)',
      ),
  }

  #  The functions Qt calls itself that QAudioEnginePrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setOutputMode': (
          ('_ZN19QAudioEnginePrivate13setOutputModeEN12QAudioEngine10Output'
           'ModeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtSpatialAudio:QAudioEngine.OutputMode'),
           )),
      ),
      'updateRoomEffects': (
          ('_ZN19QAudioEnginePrivate17updateRoomEffectsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'start': (
          ('_ZN19QAudioEnginePrivate5startEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'stop': (
          ('_ZN19QAudioEnginePrivate4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setPaused': (
          ('_ZN19QAudioEnginePrivate9setPausedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isPaused': (
          ('_ZNK19QAudioEnginePrivate8isPausedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setOutputDevice': (
          ('_ZN19QAudioEnginePrivate15setOutputDeviceERK12QAudioDevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtMultimedia:QAudioDevice'),
           )),
      ),
      'outputDevice': (
          ('_ZNK19QAudioEnginePrivate12outputDeviceEv',
           ('address', 'value', 'QtMultimedia:QAudioDevice'),
           ()),
      ),
      'addSound': (
          ('_ZN19QAudioEnginePrivate8addSoundEP25QSpatialAudioSoundPrivate',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtSpatialAudio:QSpatialAudioSoundPrivate'),
           )),
      ),
      'removeSound': (
          ('_ZN19QAudioEnginePrivate11removeSoundEP25QSpatialAudioSoundPriv'
           'ate',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtSpatialAudio:QSpatialAudioSoundPrivate'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioEnginePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_masterVolume = Field()
  m_sampleRate = Field()
  m_distanceScale = Field()
  m_position = Field()
  m_outputMode = Field()
  m_currentRoom = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_masterVolume.GET
  def _getM_masterVolume(self) -> float:
    """
    Reads Qt's data member 'float QAudioEnginePrivate::m_masterVolume'.
    """
    #  reads the data member float QAudioEnginePrivate::m_masterVolume
    return self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate14m_masterVolume',
    )

  @m_sampleRate.GET
  def _getM_sampleRate(self) -> int:
    """
    Reads Qt's data member 'int QAudioEnginePrivate::m_sampleRate'.
    """
    #  reads the data member const int QAudioEnginePrivate::m_sampleRate
    return self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate12m_sampleRate',
    )

  @m_distanceScale.GET
  def _getM_distanceScale(self) -> float:
    """
    Reads Qt's data member 'float QAudioEnginePrivate::m_distanceScale'.
    """
    #  reads the data member float QAudioEnginePrivate::m_distanceScale
    return self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate15m_distanceScale',
    )

  @m_position.GET
  def _getM_position(self) -> Optional[QVector3D]:
    """
    Reads Qt's data member 'std::optional<QVector3D>
    QAudioEnginePrivate::m_position'.
    """
    #  reads the data member std::optional<QVector3D>
    #      QAudioEnginePrivate::m_position
    address = self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate10m_position',
    )
    if address is None:
      return None
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @m_outputMode.GET
  def _getM_outputMode(self) -> QAudioEngine.OutputMode:
    """
    Reads Qt's data member 'QAudioEngine::OutputMode
    QAudioEnginePrivate::m_outputMode'.
    """
    #  reads the data member QAudioEngine::OutputMode
    #      QAudioEnginePrivate::m_outputMode
    return QAudioEngine.OutputMode(self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate12m_outputMode',
    ))

  @m_currentRoom.GET
  def _getM_currentRoom(self) -> Optional[QAudioRoom]:
    """
    Reads Qt's data member 'QAudioRoom * QAudioEnginePrivate::m_currentRoom'.
    """
    #  reads the data member QAudioRoom * QAudioEnginePrivate::m_currentRoom
    address = self.uglySide.call(
        'ritual_get_19QAudioEnginePrivate13m_currentRoom',
    )
    from . import QAudioRoom
    return QAudioRoom._cuteAt(address)

  def sampleRate(self) -> int:
    """
    Calls Qt's 'int QAudioEnginePrivate::sampleRate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#sampleRate
    """
    #  int QAudioEnginePrivate::sampleRate() const
    return self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate10sampleRateEv',
    )

  def distanceScale(self) -> float:
    """
    Calls Qt's 'float QAudioEnginePrivate::distanceScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#distanceScale
    """
    #  float QAudioEnginePrivate::distanceScale() const
    return self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate13distanceScaleEv',
    )

  def masterVolume(self) -> float:
    """
    Calls Qt's 'float QAudioEnginePrivate::masterVolume() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#masterVolume
    """
    #  float QAudioEnginePrivate::masterVolume() const
    return self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate12masterVolumeEv',
    )

  def listenerPosition(self) -> Optional[QVector3D]:
    """
    Calls Qt's 'std::optional<QVector3D>
    QAudioEnginePrivate::listenerPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#listenerPosition

    Returns
    -------

    Optional[QVector3D]
      A new cute QVector3D around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QVector3D> QAudioEnginePrivate::listenerPosition() const
    address = self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate16listenerPositionEv',
    )
    if address is None:
      return None
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def outputMode(self) -> QAudioEngine.OutputMode:
    """
    Calls Qt's 'QAudioEngine::OutputMode QAudioEnginePrivate::outputMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#outputMode

    Returns
    -------

    QAudioEngine.OutputMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAudioEngine.OutputMode(number)' gives.
    """
    #  QAudioEngine::OutputMode QAudioEnginePrivate::outputMode() const
    return QAudioEngine.OutputMode(self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate10outputModeEv',
    ))

  def currentRoom(self) -> Optional[QAudioRoom]:
    """
    Calls Qt's 'QAudioRoom *QAudioEnginePrivate::currentRoom() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#currentRoom

    Returns
    -------

    Optional[QAudioRoom]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAudioRoom *QAudioEnginePrivate::currentRoom() const
    address = self.uglySide.call(
        'ritual_ZNK19QAudioEnginePrivate11currentRoomEv',
    )
    from . import QAudioRoom
    return QAudioRoom._cuteAt(address)

  @abstract
  def isPaused(self) -> bool:
    """
    Qt's 'bool QAudioEnginePrivate::isPaused() const', an abstract method: a
    class built on QAudioEnginePrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#isPaused
    """

  @abstract
  def outputDevice(self) -> QAudioDevice:
    """
    Qt's 'QAudioDevice QAudioEnginePrivate::outputDevice() const', an
    abstract method: a class built on QAudioEnginePrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#outputDevice

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_masterVolume.SET
  def _setM_masterVolume(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAudioEnginePrivate::m_masterVolume'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_masterVolume', value, int, float)
    #  writes the data member float QAudioEnginePrivate::m_masterVolume
    self.uglySide.call(
        'ritual_set_19QAudioEnginePrivate14m_masterVolume', value,
    )

  @m_distanceScale.SET
  def _setM_distanceScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float QAudioEnginePrivate::m_distanceScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distanceScale', value, int, float)
    #  writes the data member float QAudioEnginePrivate::m_distanceScale
    self.uglySide.call(
        'ritual_set_19QAudioEnginePrivate15m_distanceScale', value,
    )

  @m_outputMode.SET
  def _setM_outputMode(self, value: QAudioEngine.OutputMode) -> None:
    """
    Writes Qt's data member 'QAudioEngine::OutputMode
    QAudioEnginePrivate::m_outputMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAudioEngine.OutputMode):
      raise TypeException('m_outputMode', value, QAudioEngine.OutputMode)
    #  writes the data member QAudioEngine::OutputMode
    #      QAudioEnginePrivate::m_outputMode
    self.uglySide.call(
        'ritual_set_19QAudioEnginePrivate12m_outputMode', value.value,
    )

  @m_currentRoom.SET
  def _setM_currentRoom(self, value: QAudioRoom) -> None:
    """
    Writes Qt's data member 'QAudioRoom *
    QAudioEnginePrivate::m_currentRoom'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAudioRoom
    if not isinstance(value, (QAudioRoom, NoneType)):
      raise TypeException('m_currentRoom', value, QAudioRoom, NoneType)
    #  writes the data member QAudioRoom * QAudioEnginePrivate::m_currentRoom
    self.uglySide.call(
        'ritual_set_19QAudioEnginePrivate13m_currentRoom',
        self._addressOf(value),
    )

  @overload(float)
  def setDistanceScale(self, scale: float) -> None:
    """
    Calls Qt's 'void QAudioEnginePrivate::setDistanceScale(float scale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#setDistanceScale

    Parameters
    ----------

    scale : float
      Passed on as it is.
    """
    #  void QAudioEnginePrivate::setDistanceScale(float scale)
    self.uglySide.call(
        'ritual_ZN19QAudioEnginePrivate16setDistanceScaleEf', scale,
    )

  @overload(QAudioEngine.OutputMode)
  def setOutputMode(self, mode: QAudioEngine.OutputMode) -> None:
    """
    Calls Qt's 'void
    QAudioEnginePrivate::setOutputMode(QAudioEngine::OutputMode a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#setOutputMode

    Parameters
    ----------

    mode : QAudioEngine.OutputMode
      Passed on as its number.
    """
    #  void QAudioEnginePrivate::setOutputMode(QAudioEngine::OutputMode a0)
    self.uglySide.call(
        'ritual_ZN19QAudioEnginePrivate13setOutputModeEN12QAudioEngine10Out'
        'putModeE',
        mode.value,
    )

  @overload(bool)
  @abstract
  def setPaused(self, paused: bool) -> None:
    """
    Qt's 'void QAudioEnginePrivate::setPaused(bool a0)', an abstract method:
    a class built on QAudioEnginePrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#setPaused

    Parameters
    ----------

    paused : bool
      Passed on as it is.
    """

  @overload(QAudioDevice)
  @abstract
  def setOutputDevice(self, device: QAudioDevice) -> None:
    """
    Qt's 'void QAudioEnginePrivate::setOutputDevice(const QAudioDevice &a0)',
    an abstract method: a class built on QAudioEnginePrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#setOutputDevice

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """

  @overload(
      QSpatialAudioSoundPrivate,
      WAIT['QSpatialAudioPrivate.QSpatialAudioPlaybackState'],
  )
  @overload(QSpatialAudioSoundPrivate, NoneType)
  @overload(
      NoneType, WAIT['QSpatialAudioPrivate.QSpatialAudioPlaybackState'],
  )
  @overload(NoneType, NoneType)
  def setSoundPlaybackData(
      self,
      a0: Optional[QSpatialAudioSoundPrivate],
      state: Optional[QSpatialAudioPrivate.QSpatialAudioPlaybackState],
  ) -> None:
    """
    Calls Qt's 'void
    QAudioEnginePrivate::setSoundPlaybackData(QSpatialAudioSoundPrivate *a0,
    SharedPlaybackState a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#setSoundPlaybackData

    Parameters
    ----------

    a0 : Optional[QSpatialAudioSoundPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : Optional[QSpatialAudioPrivate.QSpatialAudioPlaybackState]
      Passed on as a
      std::shared_ptr<QSpatialAudioPrivate::QSpatialAudioPlaybackState> Qt
      shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  void QAudioEnginePrivate::setSoundPlaybackData(
    #      QSpatialAudioSoundPrivate *a0, SharedPlaybackState a1)
    self.uglySide.call(
        'ritual_ZN19QAudioEnginePrivate20setSoundPlaybackDataEP25QSpatialAu'
        'dioSoundPrivateSt10shared_ptrIN20QSpatialAudioPrivate26QSpatialAud'
        'ioPlaybackStateEE',
        self._addressOf(a0), self._sharedOf(state, 'QtSpatialAudio',
        'QAudioEnginePrivate__ssp_QSpatialAudioPrivate_QSpatialAudioPlaybackState'),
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
    Qt's 'QAudioEnginePrivate::QAudioEnginePrivate(int sampleRate)': the
    class is abstract, so C++ cannot make one, and the Cute++ class does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.__init__' has no cute function yet. Qt's "
        "'QAudioEnginePrivate::QAudioEnginePrivate(int sampleRate)': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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

  def q_func(self) -> Optional[QAudioEngine]:
    """
    Calls Qt's 'QAudioEngine *QAudioEnginePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#q_func

    Returns
    -------

    Optional[QAudioEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAudioEngine *QAudioEnginePrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QAudioEnginePrivate6q_funcEv')
    return QAudioEngine._cuteAt(address)

  @overload(QAudioRoom)
  @overload(NoneType)
  def addRoom(self, room: Optional[QAudioRoom]) -> None:
    """
    Calls Qt's 'void QAudioEnginePrivate::addRoom(QAudioRoom *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#addRoom

    Parameters
    ----------

    room : Optional[QAudioRoom]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAudioEnginePrivate::addRoom(QAudioRoom *a0)
    self.uglySide.call(
        'ritual_ZN19QAudioEnginePrivate7addRoomEP10QAudioRoom',
        self._addressOf(room),
    )

  @overload(QAudioRoom)
  @overload(NoneType)
  def removeRoom(self, room: Optional[QAudioRoom]) -> None:
    """
    Calls Qt's 'void QAudioEnginePrivate::removeRoom(QAudioRoom *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#removeRoom

    Parameters
    ----------

    room : Optional[QAudioRoom]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAudioEnginePrivate::removeRoom(QAudioRoom *a0)
    self.uglySide.call(
        'ritual_ZN19QAudioEnginePrivate10removeRoomEP10QAudioRoom',
        self._addressOf(room),
    )

  @abstract
  def updateRoomEffects(self) -> None:
    """
    Qt's 'void QAudioEnginePrivate::updateRoomEffects()', an abstract method:
    a class built on QAudioEnginePrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#updateRoomEffects
    """

  @abstract
  def start(self) -> None:
    """
    Qt's 'void QAudioEnginePrivate::start()', an abstract method: a class
    built on QAudioEnginePrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#start
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QAudioEnginePrivate::stop()', an abstract method: a class
    built on QAudioEnginePrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#stop
    """

  @overload(QSpatialAudioSoundPrivate)
  @overload(NoneType)
  @abstract
  def addSound(self, sound: Optional[QSpatialAudioSoundPrivate]) -> None:
    """
    Qt's 'void QAudioEnginePrivate::addSound(QSpatialAudioSoundPrivate *a0)',
    an abstract method: a class built on QAudioEnginePrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qaudioengineprivate.html#addSound

    Parameters
    ----------

    sound : Optional[QSpatialAudioSoundPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QSpatialAudioSoundPrivate)
  @overload(NoneType)
  @abstract
  def removeSound(self, sound: Optional[QSpatialAudioSoundPrivate]) -> None:
    """
    Qt's 'void QAudioEnginePrivate::removeSound(QSpatialAudioSoundPrivate
    *a0)', an abstract method: a class built on QAudioEnginePrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudioengineprivate.html#removeSound

    Parameters
    ----------

    sound : Optional[QSpatialAudioSoundPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @staticmethod
  def findSmallestRoomForListener(*__, **_) -> Never:
    """
    Qt's 'SmallestRoomForListenerResult
    QAudioEnginePrivate::findSmallestRoomForListener(QSpan<QAudioRoom *>
    rooms) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.findSmallestRoomForListener' has no cute "
        "function yet. Qt's 'SmallestRoomForListenerResult "
        "QAudioEnginePrivate::findSmallestRoomForListener(QSpan<QAudioRoom "
        "*> rooms) const': takes a type Python has no way to hand over yet.")

  @staticmethod
  def roomEffectsEnabled(*__, **_) -> Never:
    """
    Qt's 'bool QAudioEnginePrivate::roomEffectsEnabled() const': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'element_type' (aka
    'vraudio::ResonanceAudio').
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.roomEffectsEnabled' has no cute function yet. "
        "Qt's 'bool QAudioEnginePrivate::roomEffectsEnabled() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'element_type' (aka 'vraudio::ResonanceAudio').")

  @staticmethod
  def setListenerPosition(*__, **_) -> Never:
    """
    Qt's 'void
    QAudioEnginePrivate::setListenerPosition(std::optional<QVector3D> a0)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'element_type' (aka 'vraudio::ResonanceAudio').
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.setListenerPosition' has no cute function "
        "yet. Qt's 'void "
        "QAudioEnginePrivate::setListenerPosition(std::optional<QVector3D> "
        "a0)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: member access into "
        "incomplete type 'element_type' (aka 'vraudio::ResonanceAudio').")

  @staticmethod
  def setListenerRotation(*__, **_) -> Never:
    """
    Qt's 'void QAudioEnginePrivate::setListenerRotation(const QQuaternion
    &a0)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'element_type' (aka 'vraudio::ResonanceAudio').
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.setListenerRotation' has no cute function "
        "yet. Qt's 'void QAudioEnginePrivate::setListenerRotation(const "
        "QQuaternion &a0)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: member access "
        "into incomplete type 'element_type' (aka "
        "'vraudio::ResonanceAudio').")

  @staticmethod
  def setMasterVolume(*__, **_) -> Never:
    """
    Qt's 'void QAudioEnginePrivate::setMasterVolume(float a0)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'element_type' (aka
    'vraudio::ResonanceAudio').
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.setMasterVolume' has no cute function yet. "
        "Qt's 'void QAudioEnginePrivate::setMasterVolume(float a0)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'element_type' (aka 'vraudio::ResonanceAudio').")

  @staticmethod
  def setRoomEffectsEnabled(*__, **_) -> Never:
    """
    Qt's 'void QAudioEnginePrivate::setRoomEffectsEnabled(bool a0)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'element_type'
    (aka 'vraudio::ResonanceAudio').
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.setRoomEffectsEnabled' has no cute function "
        "yet. Qt's 'void QAudioEnginePrivate::setRoomEffectsEnabled(bool "
        "a0)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: member access into "
        "incomplete type 'element_type' (aka 'vraudio::ResonanceAudio').")

  @staticmethod
  def updateRooms(*__, **_) -> Never:
    """
    Qt's 'void QAudioEnginePrivate::updateRooms()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    incomplete type 'QAudioRoomPrivate' named in nested name specifier.
    """
    raise NotImplementedError(
        "'QAudioEnginePrivate.updateRooms' has no cute function yet. Qt's "
        "'void QAudioEnginePrivate::updateRooms()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: incomplete type 'QAudioRoomPrivate' named in nested "
        "name specifier.")
