"""
QAudioDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAudioDevicePrivate to be private: it declares the class in a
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
from ..QtCore import QList, QSharedData
from . import QAudioDevice, QAudioFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioDevicePrivate(QSharedData):
  """
  The cute side of Qt's QAudioDevicePrivate: a plain Python object standing
  in front of one C++ QAudioDevicePrivate.

  It is built on the cute 'QSharedData', as Qt's QAudioDevicePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QAudioDevicePrivate around as a copy, so every C++
  QAudioDevicePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAudioDevicePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'createQAudioDevice', 'handle'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QAudioDevicePrivate that Python can read are attributes, 4 in all:
  'id', 'mode', 'description', 'isDefault'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAudioDevicePrivate::~QAudioDevicePrivate()': the destructor:
    Python removes its C++ QAudioDevicePrivate by it, and has no other use
    for it.
  - Qt's 'QAudioDeviceExpected<AudioDeviceFormat>
    QAudioDevicePrivate::format() const': gives a type Python has no way to
    take yet.
  - Qt's 'QAudioDeviceExpected<QAudioFormat>
    QAudioDevicePrivate::preferredFormat() const': gives a type Python has no
    way to take yet.
  - Qt's 'QAudioDeviceExpected<int> QAudioDevicePrivate::minimumSampleRate()
    const': gives a type Python has no way to take yet.
  - Qt's 'QAudioDeviceExpected<int> QAudioDevicePrivate::maximumSampleRate()
    const': gives a type Python has no way to take yet.
  - Qt's 'QAudioDeviceExpected<int>
    QAudioDevicePrivate::minimumChannelCount() const': gives a type Python
    has no way to take yet.
  - Qt's 'QAudioDeviceExpected<int>
    QAudioDevicePrivate::maximumChannelCount() const': gives a type Python
    has no way to take yet.
  - Qt's 'QAudioDeviceExpected<QList<QAudioFormat::SampleFormat>>
    QAudioDevicePrivate::supportedSampleFormats() const': gives a type Python
    has no way to take yet.
  - Qt's 'QAudioDeviceExpected<QAudioFormat::ChannelConfig>
    QAudioDevicePrivate::channelConfiguration() const': gives a type Python
    has no way to take yet.
  - Qt's 'QAudioDeviceExpected<bool>
    QAudioDevicePrivate::isFormatSupported(const QAudioFormat &format)
    const': gives a type Python has no way to take yet.
  - Qt's 'QAudioDevicePrivate *QAudioDevicePrivate::handle(QAudioDevice
    &device)': takes in Python what 'const QAudioDevicePrivate
    *QAudioDevicePrivate::handle(const QAudioDevice &device)' takes.

  What has no ritual
  ------------------

  3 of the 18 functions Qt declares: 2 a template; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QAudioDevicePrivate is created at the first use, not by
    'QAudioDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAudioDevicePrivate back gives a copy the ritual made
    for Python, in a new cute QAudioDevicePrivate.
  - Each name of Qt's QAudioDevicePrivate that has no cute function yet,
    'channelConfiguration', 'doWithDeviceFormat', 'format',
    'isFormatSupported', 'maximumChannelCount', 'maximumSampleRate',
    'minimumChannelCount', 'minimumSampleRate', 'preferredFormat',
    'supportedSampleFormats', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QAudioDevicePrivate, each a class in here
  #  as in C++.

  class AudioDeviceFormat(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAudioDevicePrivate::AudioDeviceFormat: a plain
    Python object standing in front of one C++
    QAudioDevicePrivate::AudioDeviceFormat.

    C++ hands a QAudioDevicePrivate::AudioDeviceFormat around as a copy, so
    every C++ QAudioDevicePrivate::AudioDeviceFormat behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QAudioDevicePrivate::AudioDeviceFormat that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAudioDevicePrivate::AudioDeviceFormat that Python can read are
    attributes, 7 in all: 'preferredFormat', 'minimumSampleRate',
    'maximumSampleRate', 'minimumChannelCount', 'maximumChannelCount',
    'supportedSampleFormats', 'channelConfiguration'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAudioDevicePrivate::AudioDeviceFormat::~AudioDeviceFormat()':
      the destructor: Python removes its C++
      QAudioDevicePrivate::AudioDeviceFormat by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QAudioDevicePrivate::AudioDeviceFormat is created at the first
      use, not by 'QAudioDevicePrivate::AudioDeviceFormat(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAudioDevicePrivate::AudioDeviceFormat back gives a
      copy the ritual made for Python, in a new cute
      QAudioDevicePrivate::AudioDeviceFormat.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAudioDevicePrivate::AudioDeviceFormat'

    #  Qt's '~QAudioDevicePrivate::AudioDeviceFormat()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QAudioDevicePrivate::AudioDeviceFormat behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAudioDevicePrivate::AudioDeviceFormat, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    preferredFormat = Field()
    minimumSampleRate = Field()
    maximumSampleRate = Field()
    minimumChannelCount = Field()
    maximumChannelCount = Field()
    supportedSampleFormats = Field()
    channelConfiguration = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @preferredFormat.GET
    def _getPreferredFormat(self) -> QAudioFormat:
      """
      Reads Qt's data member 'QAudioFormat
      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QAudioDevicePrivate::AudioDeviceFormat. It keeps this
      object alive while it is held.
      """
      #  reads the data member QAudioFormat
      #      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat
      address = self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat15preferredFo'
          'rmat',
      )
      return QAudioFormat._cuteInside(address, self)

    @minimumSampleRate.GET
    def _getMinimumSampleRate(self) -> int:
      """
      Reads Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate'.
      """
      #  reads the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate
      return self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat17minimumSamp'
          'leRate',
      )

    @maximumSampleRate.GET
    def _getMaximumSampleRate(self) -> int:
      """
      Reads Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate'.
      """
      #  reads the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate
      return self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat17maximumSamp'
          'leRate',
      )

    @minimumChannelCount.GET
    def _getMinimumChannelCount(self) -> int:
      """
      Reads Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount'.
      """
      #  reads the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount
      return self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat19minimumChan'
          'nelCount',
      )

    @maximumChannelCount.GET
    def _getMaximumChannelCount(self) -> int:
      """
      Reads Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount'.
      """
      #  reads the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount
      return self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat19maximumChan'
          'nelCount',
      )

    @supportedSampleFormats.GET
    def _getSupportedSampleFormats(self) -> QList[QAudioFormat.SampleFormat]:
      """
      Reads Qt's data member 'QList<QAudioFormat::SampleFormat>
      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QAudioDevicePrivate::AudioDeviceFormat. It
      keeps this object alive while it is held.
      """
      #  reads the data member QList<QAudioFormat::SampleFormat>
      #      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats
      address = self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat22supportedSa'
          'mpleFormats',
      )
      return QList[QAudioFormat.SampleFormat]._cuteInside(address, self)

    @channelConfiguration.GET
    def _getChannelConfiguration(self) -> QAudioFormat.ChannelConfig:
      """
      Reads Qt's data member 'QAudioFormat::ChannelConfig
      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration'.
      """
      #  reads the data member QAudioFormat::ChannelConfig
      #      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration
      return QAudioFormat.ChannelConfig(self.uglySide.call(
          'ritual_get_19QAudioDevicePrivate17AudioDeviceFormat20channelConf'
          'iguration',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @preferredFormat.SET
    def _setPreferredFormat(self, value: QAudioFormat) -> None:
      """
      Writes Qt's data member 'QAudioFormat
      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QAudioFormat):
        raise TypeException('preferredFormat', value, QAudioFormat)
      #  writes the data member QAudioFormat
      #      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat15preferredFo'
          'rmat',
          self._valueOf(value),
      )

    @minimumSampleRate.SET
    def _setMinimumSampleRate(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minimumSampleRate', value, int)
      #  writes the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat17minimumSamp'
          'leRate',
          value,
      )

    @maximumSampleRate.SET
    def _setMaximumSampleRate(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maximumSampleRate', value, int)
      #  writes the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat17maximumSamp'
          'leRate',
          value,
      )

    @minimumChannelCount.SET
    def _setMinimumChannelCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minimumChannelCount', value, int)
      #  writes the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat19minimumChan'
          'nelCount',
          value,
      )

    @maximumChannelCount.SET
    def _setMaximumChannelCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maximumChannelCount', value, int)
      #  writes the data member int
      #      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat19maximumChan'
          'nelCount',
          value,
      )

    @supportedSampleFormats.SET
    def _setSupportedSampleFormats(
        self,
        value: QList[QAudioFormat.SampleFormat],
    ) -> None:
      """
      Writes Qt's data member 'QList<QAudioFormat::SampleFormat>
      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QAudioFormat.SampleFormat](value)
      if not isinstance(value, QList[QAudioFormat.SampleFormat]):
        raise TypeException(
            'supportedSampleFormats', value, QList[QAudioFormat.SampleFormat])
      #  writes the data member QList<QAudioFormat::SampleFormat>
      #      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat22supportedSa'
          'mpleFormats',
          self._valueOf(value),
      )

    @channelConfiguration.SET
    def _setChannelConfiguration(
        self,
        value: QAudioFormat.ChannelConfig,
    ) -> None:
      """
      Writes Qt's data member 'QAudioFormat::ChannelConfig
      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QAudioFormat.ChannelConfig):
        raise TypeException(
            'channelConfiguration', value, QAudioFormat.ChannelConfig)
      #  writes the data member QAudioFormat::ChannelConfig
      #      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration
      self.uglySide.call(
          'ritual_set_19QAudioDevicePrivate17AudioDeviceFormat20channelConf'
          'iguration',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AudioDeviceFormat:
      """
      Gives a new QAudioDevicePrivate::AudioDeviceFormat made by Qt's copy
      constructor: a C++ QAudioDevicePrivate::AudioDeviceFormat of its own,
      which Python owns, holding what this one holds.
      """
      return QAudioDevicePrivate.AudioDeviceFormat(self)

    def __deepcopy__(self, memo: dict) -> AudioDeviceFormat:
      """As '__copy__': C++ copies a QAudioDevicePrivate::AudioDeviceFormat whole."""
      return QAudioDevicePrivate.AudioDeviceFormat(self)

    @overload(THIS)
    def __eq__(self, rhs: QAudioDevicePrivate.AudioDeviceFormat) -> bool:
      """
      Calls Qt's 'bool operator==(const AudioDeviceFormat &lhs, const
      AudioDeviceFormat &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudiodeviceprivate-audiodeviceformat.html

      Parameters
      ----------

      rhs : QAudioDevicePrivate.AudioDeviceFormat
        Passed on as a value: Qt reads the C++
        QAudioDevicePrivate::AudioDeviceFormat, which stays Python's own.
      """
      #  bool operator==(const AudioDeviceFormat &lhs, const
      #      AudioDeviceFormat &rhs)
      return Rituals.callFrom(
          'QtMultimedia',
          'ritual_ZeqRKN19QAudioDevicePrivate17AudioDeviceFormatES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudiodeviceprivate-audiodeviceformat.html
      """
      #  QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat()
      self._noteCreation(
          QAudioDevicePrivate.AudioDeviceFormat, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAudioDevicePrivate.AudioDeviceFormat) -> None:
      """
      Notes what was given, for Qt's
      'QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat(const
      QAudioDevicePrivate::AudioDeviceFormat &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudiodeviceprivate-audiodeviceformat.html

      Parameters
      ----------

      other : QAudioDevicePrivate.AudioDeviceFormat
        Passed on as a value: Qt reads the C++
        QAudioDevicePrivate::AudioDeviceFormat, which stays Python's own.
      """
      #  QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat(const
      #      QAudioDevicePrivate::AudioDeviceFormat &other)
      self._noteCreation(
          QAudioDevicePrivate.AudioDeviceFormat, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatC1ERKS0_',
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
  @overload(THIS)
  @overload(NoneType)
  def createQAudioDevice(
      devicePrivate: Optional[QAudioDevicePrivate],
  ) -> QAudioDevice:
    """
    Calls Qt's 'QAudioDevice QAudioDevicePrivate::createQAudioDevice(std::
    unique_ptr<QAudioDevicePrivate> devicePrivate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivate.html#createQAudioDevice

    Parameters
    ----------

    devicePrivate : Optional[QAudioDevicePrivate]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QAudioDevicePrivate> of C++; Python must have owned it
      alone. None is passed on as no object.

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """
    #  QAudioDevice QAudioDevicePrivate::createQAudioDevice(std::
    #      unique_ptr<QAudioDevicePrivate> devicePrivate)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QAudioDevicePrivate18createQAudioDeviceESt10unique_ptrI'
        'S_St14default_deleteIS_EE',
        CuteMixin._addressOf(devicePrivate),
    )
    return QAudioDevice._cuteOwning(address)

  @staticmethod
  @overload(QAudioDevice)
  def handle(device: QAudioDevice) -> Optional[QAudioDevicePrivate]:
    """
    Calls Qt's 'const QAudioDevicePrivate *QAudioDevicePrivate::handle(const
    QAudioDevice &device)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiodeviceprivate.html#handle

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    Returns
    -------

    Optional[QAudioDevicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QAudioDevicePrivate *QAudioDevicePrivate::handle(const
    #      QAudioDevice &device)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QAudioDevicePrivate6handleERK12QAudioDevice',
        CuteMixin._valueOf(device),
    )
    return QAudioDevicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioDevicePrivate'

  #  Qt's '~QAudioDevicePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QAudioDevicePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QAudioDevicePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioDevicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  mode = Field()
  description = Field()
  isDefault = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QAudioDevicePrivate::id'.
    """
    #  reads the data member const QByteArray QAudioDevicePrivate::id
    address = self.uglySide.call('ritual_get_19QAudioDevicePrivate2id')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @mode.GET
  def _getMode(self) -> QAudioDevice.Mode:
    """
    Reads Qt's data member 'QAudioDevice::Mode QAudioDevicePrivate::mode'.
    """
    #  reads the data member const QAudioDevice::Mode
    #      QAudioDevicePrivate::mode
    return QAudioDevice.Mode(self.uglySide.call(
        'ritual_get_19QAudioDevicePrivate4mode',
    ))

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QAudioDevicePrivate::description'.
    """
    #  reads the data member const QString QAudioDevicePrivate::description
    return self.uglySide.call(
        'ritual_get_19QAudioDevicePrivate11description',
    )

  @isDefault.GET
  def _getIsDefault(self) -> bool:
    """
    Reads Qt's data member 'bool QAudioDevicePrivate::isDefault'.
    """
    #  reads the data member bool QAudioDevicePrivate::isDefault
    return self.uglySide.call('ritual_get_19QAudioDevicePrivate9isDefault')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isDefault.SET
  def _setIsDefault(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAudioDevicePrivate::isDefault'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDefault', value, bool)
    #  writes the data member bool QAudioDevicePrivate::isDefault
    self.uglySide.call('ritual_set_19QAudioDevicePrivate9isDefault', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAudioDevicePrivate:
    """
    Gives a new QAudioDevicePrivate made by Qt's copy constructor: a C++
    QAudioDevicePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QAudioDevicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QAudioDevicePrivate:
    """As '__copy__': C++ copies a QAudioDevicePrivate whole."""
    return QAudioDevicePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QAudioDevice.Mode, str, bool, AudioDeviceFormat)
  def __init__(
      self,
      i: QByteArray,
      m: QAudioDevice.Mode,
      description: str,
      isDefault: bool,
      format: AudioDeviceFormat,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAudioDevicePrivate::QAudioDevicePrivate(const QByteArray &i,
    QAudioDevice::Mode m, QString description, bool isDefault,
    AudioDeviceFormat format)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivate.html#QAudioDevicePrivate

    Parameters
    ----------

    i : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    m : QAudioDevice.Mode
      Passed on as its number.

    description : str
      Passed on as it is: a QString is made of it for the call.

    isDefault : bool
      Passed on as it is.

    format : AudioDeviceFormat
      Passed on as a value: Qt reads the C++
      QAudioDevicePrivate::AudioDeviceFormat, which stays Python's own.
    """
    #  QAudioDevicePrivate::QAudioDevicePrivate(const QByteArray &i,
    #      QAudioDevice::Mode m, QString description, bool isDefault,
    #      AudioDeviceFormat format)
    self._noteCreation(QAudioDevicePrivate, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QAudioDevicePrivateC1ERK10QByteArrayN12QAudioDevice4Mod'
        'eE7QStringbNS_17AudioDeviceFormatE',
        self._valueOf(i), m.value, description, isDefault,
        self._valueOf(format),
    ))

  @overload(THIS)
  def __init__(self, a0: QAudioDevicePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAudioDevicePrivate::QAudioDevicePrivate(const QAudioDevicePrivate
    &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiodeviceprivate.html#QAudioDevicePrivate

    Parameters
    ----------

    a0 : QAudioDevicePrivate
      Passed on as a value: Qt reads the C++ QAudioDevicePrivate, which stays
      Python's own.
    """
    #  QAudioDevicePrivate::QAudioDevicePrivate(const QAudioDevicePrivate
    #      &a0)
    self._noteCreation(QAudioDevicePrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QAudioDevicePrivateC1ERKS_',
        self._valueOf(a0),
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

  @staticmethod
  def channelConfiguration(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<QAudioFormat::ChannelConfig>
    QAudioDevicePrivate::channelConfiguration() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.channelConfiguration' has no cute function "
        "yet. Qt's 'QAudioDeviceExpected<QAudioFormat::ChannelConfig> "
        "QAudioDevicePrivate::channelConfiguration() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def doWithDeviceFormat(*__, **_) -> Never:
    """
    Qt's 'QAudioDevicePrivate::doWithDeviceFormat': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.doWithDeviceFormat' has no cute function yet. "
        "Qt's 'QAudioDevicePrivate::doWithDeviceFormat': a template: a "
        "pattern and no single function.")

  @staticmethod
  def format(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<AudioDeviceFormat>
    QAudioDevicePrivate::format() const': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.format' has no cute function yet. Qt's "
        "'QAudioDeviceExpected<AudioDeviceFormat> "
        "QAudioDevicePrivate::format() const': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def isFormatSupported(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<bool>
    QAudioDevicePrivate::isFormatSupported(const QAudioFormat &format)
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.isFormatSupported' has no cute function yet. "
        "Qt's 'QAudioDeviceExpected<bool> "
        "QAudioDevicePrivate::isFormatSupported(const QAudioFormat &format) "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def maximumChannelCount(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<int>
    QAudioDevicePrivate::maximumChannelCount() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.maximumChannelCount' has no cute function "
        "yet. Qt's 'QAudioDeviceExpected<int> "
        "QAudioDevicePrivate::maximumChannelCount() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def maximumSampleRate(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<int> QAudioDevicePrivate::maximumSampleRate()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.maximumSampleRate' has no cute function yet. "
        "Qt's 'QAudioDeviceExpected<int> "
        "QAudioDevicePrivate::maximumSampleRate() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def minimumChannelCount(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<int>
    QAudioDevicePrivate::minimumChannelCount() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.minimumChannelCount' has no cute function "
        "yet. Qt's 'QAudioDeviceExpected<int> "
        "QAudioDevicePrivate::minimumChannelCount() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def minimumSampleRate(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<int> QAudioDevicePrivate::minimumSampleRate()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.minimumSampleRate' has no cute function yet. "
        "Qt's 'QAudioDeviceExpected<int> "
        "QAudioDevicePrivate::minimumSampleRate() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def preferredFormat(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<QAudioFormat>
    QAudioDevicePrivate::preferredFormat() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.preferredFormat' has no cute function yet. "
        "Qt's 'QAudioDeviceExpected<QAudioFormat> "
        "QAudioDevicePrivate::preferredFormat() const': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def supportedSampleFormats(*__, **_) -> Never:
    """
    Qt's 'QAudioDeviceExpected<QList<QAudioFormat::SampleFormat>>
    QAudioDevicePrivate::supportedSampleFormats() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QAudioDevicePrivate.supportedSampleFormats' has no cute function "
        "yet. Qt's 'QAudioDeviceExpected<QList<QAudioFormat::SampleFormat>> "
        "QAudioDevicePrivate::supportedSampleFormats() const': gives a type "
        "Python has no way to take yet.")
