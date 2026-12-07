"""
QAudioInput binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qaudioinput.h, Qt 6.12.0. Changes made here are lost,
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
  from . import QAudioDevice, QPlatformAudioInput
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioInput(QObject):
  """
  The cute side of Qt's QAudioInput: a plain Python object standing in front
  of one C++ QAudioInput.

  It is built on the cute 'QObject', as Qt's QAudioInput is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioInput that has a ritual and that Python can
  call so far, 13 names in all: 'metaObject', 'tr', 'device', 'volume',
  'isMuted', 'setDevice', 'setVolume', 'setMuted', 'deviceChanged',
  'volumeChanged', 'mutedChanged', 'handle', 'setDisconnectFunction'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAudioInput that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAudioInput::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QAudioInput::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAudioInput::~QAudioInput()': the destructor: Python never removes
    a C++ QAudioInput.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAudioInput is created at the first use, not by
    'QAudioInput(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioInput.
  - Qt tells when it has removed the C++ QAudioInput. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Qt's 'setDisconnectFunction' is written by hand, on a ritual written
    by hand: any function of Python taking no arguments is taken, as
    'setDisconnectFunction(function)', and None as C++'s empty function.
    Qt calls it once, when it lets go of it: at the next one, or as it
    removes the QAudioInput. Python holds it as long as Qt does, and what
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
    Calls Qt's 'QString QAudioInput::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#tr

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
    #  QString QAudioInput::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QAudioInput2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioInput'
  #  The signals Qt declares in QAudioInput, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('deviceChanged', 'volumeChanged', 'mutedChanged')

  #  A C++ QAudioInput Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioInput'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioInput, each read and written by rituals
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
  def _getD(self) -> Optional[QPlatformAudioInput]:
    """
    Reads Qt's data member 'QPlatformAudioInput * QAudioInput::d'.
    """
    #  reads the data member QPlatformAudioInput * QAudioInput::d
    address = self.uglySide.call('ritual_get_11QAudioInput1d')
    from . import QPlatformAudioInput
    return QPlatformAudioInput._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAudioInput::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAudioInput::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QAudioInput10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def device(self) -> QAudioDevice:
    """
    Calls Qt's 'QAudioDevice QAudioInput::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#device

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """
    #  QAudioDevice QAudioInput::device() const
    address = self.uglySide.call('ritual_ZNK11QAudioInput6deviceEv')
    from . import QAudioDevice
    return QAudioDevice._cuteOwning(address)

  def volume(self) -> float:
    """
    Calls Qt's 'float QAudioInput::volume() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#volume
    """
    #  float QAudioInput::volume() const
    return self.uglySide.call('ritual_ZNK11QAudioInput6volumeEv')

  def isMuted(self) -> bool:
    """
    Calls Qt's 'bool QAudioInput::isMuted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#isMuted
    """
    #  bool QAudioInput::isMuted() const
    return self.uglySide.call('ritual_ZNK11QAudioInput7isMutedEv')

  def handle(self) -> Optional[QPlatformAudioInput]:
    """
    Calls Qt's 'QPlatformAudioInput *QAudioInput::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#handle

    Returns
    -------

    Optional[QPlatformAudioInput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioInput *QAudioInput::handle() const
    address = self.uglySide.call('ritual_ZNK11QAudioInput6handleEv')
    from . import QPlatformAudioInput
    return QPlatformAudioInput._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPlatformAudioInput) -> None:
    """
    Writes Qt's data member 'QPlatformAudioInput * QAudioInput::d'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPlatformAudioInput
    if not isinstance(value, (QPlatformAudioInput, NoneType)):
      raise TypeException('d', value, QPlatformAudioInput, NoneType)
    #  writes the data member QPlatformAudioInput * QAudioInput::d
    self.uglySide.call('ritual_set_11QAudioInput1d', self._addressOf(value))

  @overload(QAudioDevice)
  def setDevice(self, device: QAudioDevice) -> None:
    """
    Calls Qt's 'void QAudioInput::setDevice(const QAudioDevice &device)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#setDevice

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.
    """
    #  void QAudioInput::setDevice(const QAudioDevice &device)
    self.uglySide.call(
        'ritual_ZN11QAudioInput9setDeviceERK12QAudioDevice',
        self._valueOf(device),
    )

  @overload(float)
  def setVolume(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioInput::setVolume(float volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#setVolume

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioInput::setVolume(float volume)
    self.uglySide.call('ritual_ZN11QAudioInput9setVolumeEf', volume)

  @overload(bool)
  def setMuted(self, muted: bool) -> None:
    """
    Calls Qt's 'void QAudioInput::setMuted(bool muted)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#setMuted

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QAudioInput::setMuted(bool muted)
    self.uglySide.call('ritual_ZN11QAudioInput8setMutedEb', muted)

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
    Notes what was given, for Qt's 'QAudioInput::QAudioInput(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#QAudioInput

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioInput::QAudioInput(QObject *parent)
    self._noteCreation(QAudioInput, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QAudioInputC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QAudioDevice)
  @overload(QAudioDevice, QObject)
  @overload(QAudioDevice, NoneType)
  def __init__(
      self,
      deviceInfo: QAudioDevice,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QAudioInput::QAudioInput(const
    QAudioDevice &deviceInfo, QObject *parent)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#QAudioInput

    Parameters
    ----------

    deviceInfo : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAudioInput::QAudioInput(const QAudioDevice &deviceInfo, QObject
    #      *parent)
    self._noteCreation(QAudioInput, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QAudioInputC1ERK12QAudioDeviceP7QObject',
        self._valueOf(deviceInfo), self._addressOf(parent, 'QObject'),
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
    Calls Qt's 'void QAudioInput::deviceChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#deviceChanged
    """
    #  void QAudioInput::deviceChanged()
    self.uglySide.call('ritual_ZN11QAudioInput13deviceChangedEv')

  @overload(float)
  def volumeChanged(self, volume: float) -> None:
    """
    Calls Qt's 'void QAudioInput::volumeChanged(float volume)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#volumeChanged

    Parameters
    ----------

    volume : float
      Passed on as it is.
    """
    #  void QAudioInput::volumeChanged(float volume)
    self.uglySide.call('ritual_ZN11QAudioInput13volumeChangedEf', volume)

  @overload(bool)
  def mutedChanged(self, muted: bool) -> None:
    """
    Calls Qt's 'void QAudioInput::mutedChanged(bool muted)'.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html#mutedChanged

    Parameters
    ----------

    muted : bool
      Passed on as it is.
    """
    #  void QAudioInput::mutedChanged(bool muted)
    self.uglySide.call('ritual_ZN11QAudioInput12mutedChangedEb', muted)

  @overload(NoneType)
  @overload(object)
  def setDisconnectFunction(
      self,
      disconnectFunction: Optional[object],
  ) -> None:
    """
    Gives Qt a function of Python to call once, when Qt lets go of it, as
    Qt's 'void QAudioInput::setDisconnectFunction(std::function<void ()>
    disconnectFunction)' takes a function of C++:
    'audioInput.setDisconnectFunction(function)'. Written by hand, on a
    ritual written by hand: Qt is handed a functor of C++ that calls the
    function of Python. None stands for C++'s empty function, '{}'.

    Qt holds one such function at a time. Handed a new one, or None, Qt
    first calls the one it holds and lets go of it, and Qt calls and lets
    go of the one it holds when it removes the QAudioInput. Qt's
    QMediaCaptureSession sets one of its own on the QAudioInput it is
    given, and takes it back so, which calls a function set here first.
    Python holds the function exactly as long as Qt holds it, and lets go
    of it when Qt does. What it raises is kept by 'Rituals.keepException'
    and raised where Python next comes back from Qt, as from this call
    when Qt calls the function it held. While one is still to be raised,
    Qt's call of the function is let pass and the function is not
    called, as no function of Python is asked by Qt then.

    Qt's own words: https://doc.qt.io/qt-6/qaudioinput.html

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
    ritual = 'ritual_cute_audio_input_set_disconnect_function'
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
        infoSpec = """Qt's 'QAudioInput::setDisconnectFunction' calls the
        function with nothing, which %r does not take: %s."""
        info = infoSpec % (disconnectFunction, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    hold = QAudioInput._getDisconnectHold()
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
    kept = QAudioInput._getDisconnectHold.__dict__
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
