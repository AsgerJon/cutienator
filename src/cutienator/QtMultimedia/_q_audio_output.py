"""
QAudioOutput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qaudiooutput.h, Qt 6.12.0. Changes made here are lost,
#  save '_getDisconnectHold', 'setDisconnectFunction', written by hand
#  on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QAudioDevice, QPlatformAudioOutput
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioOutput(QObject):
  """
  The cute side of Qt's QAudioOutput: a plain Python object standing in front
  of one C++ QAudioOutput.

  It is built on the cute 'QObject', as Qt's QAudioOutput is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioOutput that has a ritual and that Python can
  call so far, 13 names in all: 'metaObject', 'tr', 'device', 'volume',
  'isMuted', 'setDevice', 'setVolume', 'setMuted', 'deviceChanged',
  'volumeChanged', 'mutedChanged', 'handle', 'setDisconnectFunction'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAudioOutput that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAudioOutput::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QAudioOutput::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAudioOutput::~QAudioOutput()': the destructor: Python never
    removes a C++ QAudioOutput.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAudioOutput is created at the first use, not by
    'QAudioOutput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioOutput.
  - Qt tells when it has removed the C++ QAudioOutput. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'setDisconnectFunction' is written by hand, on a ritual written
    by hand: any function of Python taking no arguments is taken, as
    'setDisconnectFunction(function)', and None as C++'s empty function.
    Qt calls it once, when it lets go of it: at the next one, or as it
    removes the QAudioOutput. Python holds it as long as Qt does, and what
    it raises is kept and raised where Python next comes back from Qt.
  """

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
    Calls Qt's 'QString QAudioOutput::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#tr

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
    #  QString QAudioOutput::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QAudioOutput2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioOutput'
  #  The signals Qt declares in QAudioOutput, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('deviceChanged', 'volumeChanged', 'mutedChanged')

  #  A C++ QAudioOutput Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioOutput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioOutput, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QPlatformAudioOutput]:
    """
    Reads Qt's data member 'QPlatformAudioOutput * QAudioOutput::d'.
    """
    #  reads the data member QPlatformAudioOutput * QAudioOutput::d
    address = self.uglySide.call('ritual_get_12QAudioOutput1d')
    from . import QPlatformAudioOutput
    return QPlatformAudioOutput._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAudioOutput::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAudioOutput::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QAudioOutput10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def device(self) -> QAudioDevice:
    """
    Calls Qt's 'QAudioDevice QAudioOutput::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#device

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """
    #  QAudioDevice QAudioOutput::device() const
    address = self.uglySide.call('ritual_ZNK12QAudioOutput6deviceEv')
    from . import QAudioDevice
    return QAudioDevice._cuteOwning(address)

  def volume(self) -> float:
    """
    Calls Qt's 'float QAudioOutput::volume() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#volume
    """
    #  float QAudioOutput::volume() const
    return self.uglySide.call('ritual_ZNK12QAudioOutput6volumeEv')

  def isMuted(self) -> bool:
    """
    Calls Qt's 'bool QAudioOutput::isMuted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#isMuted
    """
    #  bool QAudioOutput::isMuted() const
    return self.uglySide.call('ritual_ZNK12QAudioOutput7isMutedEv')

  def handle(self) -> Optional[QPlatformAudioOutput]:
    """
    Calls Qt's 'QPlatformAudioOutput *QAudioOutput::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#handle

    Returns
    -------

    Optional[QPlatformAudioOutput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioOutput *QAudioOutput::handle() const
    address = self.uglySide.call('ritual_ZNK12QAudioOutput6handleEv')
    from . import QPlatformAudioOutput
    return QPlatformAudioOutput._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPlatformAudioOutput) -> None:
    """
    Writes Qt's data member 'QPlatformAudioOutput * QAudioOutput::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformAudioOutput
    if not isinstance(value, (QPlatformAudioOutput, NoneType)):
      raise TypeException('d', value, QPlatformAudioOutput, NoneType)
    #  writes the data member QPlatformAudioOutput * QAudioOutput::d
    self.uglySide.call('ritual_set_12QAudioOutput1d', self._addressOf(value))

  @overload(QAudioDevice)
  def setDevice(self, device: QAudioDevice) -> None:
    """
    Calls Qt's 'void QAudioOutput::setDevice(const QAudioDevice &device)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#setDevice

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  void QAudioOutput::setDevice(const QAudioDevice &device)
    self.uglySide.call(
        'ritual_ZN12QAudioOutput9setDeviceERK12QAudioDevice',
        self._valueOf(device),
    )

  @overload(float)
  def setVolume(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioOutput::setVolume(float volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioOutput::setVolume(float volume)
    self.uglySide.call('ritual_ZN12QAudioOutput9setVolumeEf', volume)

  @overload(bool)
  def setMuted(self, muted: bool) -> None:
    """
    Calls Qt's 'void QAudioOutput::setMuted(bool muted)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#setMuted

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QAudioOutput::setMuted(bool muted)
    self.uglySide.call('ritual_ZN12QAudioOutput8setMutedEb', muted)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QAudioOutput::QAudioOutput(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#QAudioOutput

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioOutput::QAudioOutput(QObject *parent)
    self._noteCreation(QAudioOutput, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QAudioOutputC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QAudioDevice)
  @overload(QAudioDevice, QObject)
  @overload(QAudioDevice, NoneType)
  def __init__(
      self,
      device: QAudioDevice,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QAudioOutput::QAudioOutput(const
    QAudioDevice &device, QObject *parent)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#QAudioOutput

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioOutput::QAudioOutput(const QAudioDevice &device, QObject
    #      *parent)
    self._noteCreation(QAudioOutput, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN12QAudioOutputC1ERK12QAudioDeviceP7QObject',
        self._valueOf(device), self._addressOf(parent, 'QObject'),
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

  def deviceChanged(self) -> None:
    """
    Calls Qt's 'void QAudioOutput::deviceChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#deviceChanged
    """
    #  void QAudioOutput::deviceChanged()
    self.uglySide.call('ritual_ZN12QAudioOutput13deviceChangedEv')

  @overload(float)
  def volumeChanged(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioOutput::volumeChanged(float volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#volumeChanged

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioOutput::volumeChanged(float volume)
    self.uglySide.call('ritual_ZN12QAudioOutput13volumeChangedEf', volume)

  @overload(bool)
  def mutedChanged(self, muted: bool) -> None:
    """
    Calls Qt's 'void QAudioOutput::mutedChanged(bool muted)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html#mutedChanged

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QAudioOutput::mutedChanged(bool muted)
    self.uglySide.call('ritual_ZN12QAudioOutput12mutedChangedEb', muted)

  @overload(NoneType)
  @overload(object)
  def setDisconnectFunction(
      self,
      disconnectFunction: Optional[object],
  ) -> None:
    """
    Gives Qt a function of Python to call once, when Qt lets go of it, as
    Qt's 'void QAudioOutput::setDisconnectFunction(std::function<void ()>
    disconnectFunction)' takes a function of C++:
    'audioOutput.setDisconnectFunction(function)'. Written by hand, on a
    ritual written by hand: Qt is handed a functor of C++ that calls the
    function of Python. None stands for C++'s empty function, '{}'.

    Qt holds one such function at a time. Handed a new one, or None, Qt
    first calls the one it holds and lets go of it, and Qt calls and lets
    go of the one it holds when it removes the QAudioOutput. Qt's
    QMediaPlayer and QMediaCaptureSession set one of their own on the
    QAudioOutput they are given, and take it back so, which calls a
    function set here first.
    Python holds the function exactly as long as Qt holds it, and lets go
    of it when Qt does. What it raises is kept by 'Rituals.keepException'
    and raised where Python next comes back from Qt, as from this call
    when Qt calls the function it held. While one is still to be raised,
    Qt's call of the function is let pass and the function is not
    called, as no function of Python is asked by Qt then.

    Qt's own words: https://doc.qt.io/qt-6/qaudiooutput.html

    Parameters
    ----------

    disconnectFunction : Optional[object]
      Any function of Python taking no arguments, or None for none.

    Raises
    ------

    TypeException
      'disconnectFunction' cannot be called.

    TypeError
      'disconnectFunction' cannot be called with no arguments, which the
      C++ compiler refuses. Neither reaches C++.
    """
    import ctypes
    import inspect
    from collections.abc import Callable
    ritual = 'ritual_cute_audio_output_set_disconnect_function'
    if disconnectFunction is None:
      self.uglySide.call(ritual, None, None, None)
      return
    if not callable(disconnectFunction):
      raise TypeException(
          'disconnectFunction', disconnectFunction, Callable, NoneType)
    #  What the C++ compiler asks of the functor: it takes nothing. A
    #  function Python cannot read the parameters of is taken as it is.
    try:
      signature = inspect.signature(disconnectFunction)
    except (TypeError, ValueError):
      signature = None
    if signature is not None:
      try:
        signature.bind()
      except TypeError as typeError:
        infoSpec = """Qt's 'QAudioOutput::setDisconnectFunction' calls the
        function with nothing, which %r does not take: %s."""
        info = infoSpec % (disconnectFunction, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    hold = QAudioOutput._getDisconnectHold()
    key = next(hold[3])
    hold[2][key] = disconnectFunction
    try:
      self.uglySide.call(
          ritual,
          ctypes.cast(hold[0], ctypes.c_void_p).value,
          ctypes.cast(hold[1], ctypes.c_void_p).value,
          key)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        hold[2].pop(key, None)
      raise

  @staticmethod
  def _getDisconnectHold() -> list:
    """Gives what 'setDisconnectFunction' holds, made at the first call
    and kept as long as the program runs, as C++ keeps only the
    addresses of the first two: the function of C Qt calls, the one it
    calls when it lets go of a function, the functions of Python Qt may
    still call, by key, and the counter the keys come from. Written by
    hand."""
    import ctypes
    import itertools
    kept = QAudioOutput._getDisconnectHold.__dict__
    found = kept.get('hold', None)
    if found is None:
      functions = dict()

      def call(key: int) -> None:
        """Calls for Qt the function held under a key, unless an
        exception is still to be raised: no function of Python is
        asked by Qt then, as 'Rituals.keepException' says."""
        try:
          if not Rituals.hasKeptException():
            functions[key]()
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function held under a key, as Qt does."""
        functions.pop(key, None)

      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      made = [shape(call), shape(drop), functions, itertools.count(1)]
      #  This function's own dictionary holds it. 'setdefault' keeps the
      #  first one made and gives that one to everyone, also where two
      #  threads come here at once: no function of C goes while Qt may
      #  hold its address.
      found = kept.setdefault('hold', made)
    return found
