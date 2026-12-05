"""
QPlatformAudioOutput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformaudiooutput_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlatformAudioOutput to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAudioDevice, QAudioOutput
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioOutput = WAIT['QAudioOutput']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAudioOutput(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformAudioOutput: a plain Python object standing
  in front of one C++ QPlatformAudioOutput.

  C++ hands a QPlatformAudioOutput around as a copy, so every C++
  QPlatformAudioOutput behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformAudioOutput that has a ritual and that
  Python can call so far, 3 names in all: 'setAudioDevice', 'setMuted',
  'setVolume'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QPlatformAudioOutput that Python can read are
  attributes, 4 in all: 'q', 'device', 'volume', 'muted'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformAudioOutput::~QPlatformAudioOutput()': the destructor:
    Python removes its C++ QPlatformAudioOutput by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlatformAudioOutput is created at the first use, not by
    'QPlatformAudioOutput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformAudioOutput back gives a copy the ritual
    made for Python, in a new cute QPlatformAudioOutput.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformAudioOutput'

  #  A C++ QPlatformAudioOutput Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformAudioOutput'

  #  The functions Qt calls itself that QPlatformAudioOutput is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setAudioDevice': (
          ('_ZN20QPlatformAudioOutput14setAudioDeviceERK12QAudioDevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtMultimedia:QAudioDevice'),
           )),
      ),
      'setMuted': (
          ('_ZN20QPlatformAudioOutput8setMutedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setVolume': (
          ('_ZN20QPlatformAudioOutput9setVolumeEf',
           ('nothing', 'nothing', ''),
           (
               ('float', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QPlatformAudioOutput()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformAudioOutput behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPlatformAudioOutputD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformAudioOutput, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  device = Field()
  volume = Field()
  muted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QAudioOutput]:
    """
    Reads Qt's data member 'QAudioOutput * QPlatformAudioOutput::q'.
    """
    #  reads the data member QAudioOutput *const QPlatformAudioOutput::q
    address = self.uglySide.call('ritual_get_20QPlatformAudioOutput1q')
    from . import QAudioOutput
    return QAudioOutput._cuteAt(address)

  @device.GET
  def _getDevice(self) -> QAudioDevice:
    """
    Reads Qt's data member 'QAudioDevice QPlatformAudioOutput::device' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlatformAudioOutput. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAudioDevice QPlatformAudioOutput::device
    address = self.uglySide.call('ritual_get_20QPlatformAudioOutput6device')
    from . import QAudioDevice
    return QAudioDevice._cuteInside(address, self)

  @volume.GET
  def _getVolume(self) -> float:
    """
    Reads Qt's data member 'float QPlatformAudioOutput::volume'.
    """
    #  reads the data member float QPlatformAudioOutput::volume
    return self.uglySide.call('ritual_get_20QPlatformAudioOutput6volume')

  @muted.GET
  def _getMuted(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformAudioOutput::muted'.
    """
    #  reads the data member bool QPlatformAudioOutput::muted
    return self.uglySide.call('ritual_get_20QPlatformAudioOutput5muted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.SET
  def _setDevice(self, value: QAudioDevice) -> None:
    """
    Writes Qt's data member 'QAudioDevice QPlatformAudioOutput::device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioDevice
    if not isinstance(value, QAudioDevice):
      raise TypeException('device', value, QAudioDevice)
    #  writes the data member QAudioDevice QPlatformAudioOutput::device
    self.uglySide.call(
        'ritual_set_20QPlatformAudioOutput6device', self._valueOf(value),
    )

  @volume.SET
  def _setVolume(self, value: float) -> None:
    """
    Writes Qt's data member 'float QPlatformAudioOutput::volume'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('volume', value, int, float)
    #  writes the data member float QPlatformAudioOutput::volume
    self.uglySide.call('ritual_set_20QPlatformAudioOutput6volume', value)

  @muted.SET
  def _setMuted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformAudioOutput::muted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('muted', value, bool)
    #  writes the data member bool QPlatformAudioOutput::muted
    self.uglySide.call('ritual_set_20QPlatformAudioOutput5muted', value)

  @overload(QAudioDevice)
  def setAudioDevice(self, device: QAudioDevice) -> None:
    """
    Calls Qt's 'void QPlatformAudioOutput::setAudioDevice(const QAudioDevice
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiooutput.html#setAudioDevice

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  void QPlatformAudioOutput::setAudioDevice(const QAudioDevice &a0)
    ritual = (
        'ritual_ZN20QPlatformAudioOutput14setAudioDeviceERK12QAudioDevice')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlatformAudioOutput14setAudioDeviceERK12QAudioDe'
          'vice')
    self.uglySide.call(ritual, self._valueOf(device))

  @overload(bool)
  def setMuted(self, muted: bool) -> None:
    """
    Calls Qt's 'void QPlatformAudioOutput::setMuted(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiooutput.html#setMuted

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QPlatformAudioOutput::setMuted(bool a0)
    ritual = 'ritual_ZN20QPlatformAudioOutput8setMutedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlatformAudioOutput8setMutedEb'
    self.uglySide.call(ritual, muted)

  @overload(float)
  def setVolume(self, a0: float) -> None:
    """
    Calls Qt's 'void QPlatformAudioOutput::setVolume(float a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiooutput.html#setVolume

    Parameters
    ----------

    a0 : float
      Passed on as it is.
    """
    #  void QPlatformAudioOutput::setVolume(float a0)
    ritual = 'ritual_ZN20QPlatformAudioOutput9setVolumeEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlatformAudioOutput9setVolumeEf'
    self.uglySide.call(ritual, a0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformAudioOutput:
    """
    Gives a new QPlatformAudioOutput made by Qt's copy constructor: a C++
    QPlatformAudioOutput of its own, which Python owns, holding what this one
    holds.
    """
    return QPlatformAudioOutput(self)

  def __deepcopy__(self, memo: dict) -> QPlatformAudioOutput:
    """As '__copy__': C++ copies a QPlatformAudioOutput whole."""
    return QPlatformAudioOutput(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAudioOutput)
  @overload(NoneType)
  def __init__(self, qq: Optional[QAudioOutput]) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAudioOutput::QPlatformAudioOutput(QAudioOutput *qq)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiooutput.html#QPlatformAudioOutput

    Parameters
    ----------

    qq : Optional[QAudioOutput]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPlatformAudioOutput::QPlatformAudioOutput(QAudioOutput *qq)
    self._noteCreation(QPlatformAudioOutput, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QPlatformAudioOutputC1EP12QAudioOutput',
        self._addressOf(qq),
    ))

  @overload(THIS)
  def __init__(self, other: QPlatformAudioOutput) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAudioOutput::QPlatformAudioOutput(const QPlatformAudioOutput
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiooutput.html#QPlatformAudioOutput

    Parameters
    ----------

    other : QPlatformAudioOutput
      Passed on as a value: Qt reads the C++ QPlatformAudioOutput, which
      stays Python's own.
    """
    #  QPlatformAudioOutput::QPlatformAudioOutput(const QPlatformAudioOutput
    #      &other)
    self._noteCreation(QPlatformAudioOutput, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QPlatformAudioOutputC1ERKS_',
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
