"""
QPlatformAudioSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiosystem_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlatformAudioSource to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QPlatformAudioEndpointBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QMetaObject
  from . import QAudioDevice, QAudioFormat, QAudioSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioFormat = WAIT['QAudioFormat']
  QAudioSource = WAIT['QAudioSource']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAudioSource(QPlatformAudioEndpointBase):
  """
  The cute side of Qt's QPlatformAudioSource: a plain Python object standing
  in front of one C++ QPlatformAudioSource.

  It is built on the cute 'QPlatformAudioEndpointBase', as Qt's
  QPlatformAudioSource is built on Qt's QPlatformAudioEndpointBase, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformAudioSource that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'start',
  'stop', 'reset', 'suspend', 'resume', 'bytesReady', 'setBufferSize',
  'bufferSize', 'processedUSecs', 'hasCallbackAPI', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QPlatformAudioSource that Python can read are attributes, 1 in all:
  'elapsedTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformAudioSource::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPlatformAudioSource::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QPlatformAudioSource::~QPlatformAudioSource()': the destructor:
    Python never removes a C++ QPlatformAudioSource.
  - Qt's 'void QPlatformAudioSource::setNativePeriodFrames(std::
    optional<NativePeriodFrames> a0)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'std::optional<NativePeriodFrames>
    QPlatformAudioSource::nativePeriodFrames()': gives the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'void QPlatformAudioSource::start(AudioCallback &&a0)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 23 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformAudioSource is created at the first use, not by
    'QPlatformAudioSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformAudioSource.
  - Qt tells when it has removed the C++ QPlatformAudioSource. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPlatformAudioSource that has no cute function yet,
    'nativePeriodFrames', 'setNativePeriodFrames', holds a function that
    raises 'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString QPlatformAudioSource::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#tr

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
    #  QString QPlatformAudioSource::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QPlatformAudioSource2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QAudioSource)
  def get(source: QAudioSource) -> Optional[QPlatformAudioSource]:
    """
    Calls Qt's 'QPlatformAudioSource *QPlatformAudioSource::get(const
    QAudioSource &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#get

    Parameters
    ----------

    source : QAudioSource
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QPlatformAudioSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioSource *QPlatformAudioSource::get(const QAudioSource
    #      &a0)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QPlatformAudioSource3getERK12QAudioSource',
        CuteMixin._addressOf(source),
    )
    return QPlatformAudioSource._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformAudioSource'

  #  A C++ QPlatformAudioSource Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformAudioSource'

  #  The functions Qt calls itself that QPlatformAudioSource is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'setNativePeriodFrames': (
          'void '
          'QPlatformAudioSource::setNativePeriodFrames(std::optional<Native'
          'PeriodFrames>)',
      ),
      'nativePeriodFrames': (
          'std::optional<NativePeriodFrames> '
          'QPlatformAudioSource::nativePeriodFrames()',
      ),
  }

  #  The functions Qt calls itself that QPlatformAudioSource is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'start': (
          ('_ZN20QPlatformAudioSource5startEP9QIODevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
           )),
          ('_ZN20QPlatformAudioSource5startEv',
           ('address', 'address', 'QtCore:QIODevice'),
           ()),
      ),
      'stop': (
          ('_ZN20QPlatformAudioSource4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reset': (
          ('_ZN20QPlatformAudioSource5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'suspend': (
          ('_ZN20QPlatformAudioSource7suspendEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resume': (
          ('_ZN20QPlatformAudioSource6resumeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'bytesReady': (
          ('_ZNK20QPlatformAudioSource10bytesReadyEv',
           ('long long', 'number', ''),
           ()),
      ),
      'setBufferSize': (
          ('_ZN20QPlatformAudioSource13setBufferSizeEx',
           ('nothing', 'nothing', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'bufferSize': (
          ('_ZNK20QPlatformAudioSource10bufferSizeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'processedUSecs': (
          ('_ZNK20QPlatformAudioSource14processedUSecsEv',
           ('long long', 'number', ''),
           ()),
      ),
      'hasCallbackAPI': (
          ('_ZN20QPlatformAudioSource14hasCallbackAPIEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformAudioSource, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  elapsedTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elapsedTime.GET
  def _getElapsedTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QPlatformAudioSource::elapsedTime'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPlatformAudioSource. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QPlatformAudioSource::elapsedTime
    address = self.uglySide.call(
        'ritual_get_20QPlatformAudioSource11elapsedTime',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformAudioSource::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformAudioSource::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformAudioSource10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def bytesReady(self) -> int:
    """
    Qt's 'qsizetype QPlatformAudioSource::bytesReady() const', an abstract
    method: a class built on QPlatformAudioSource writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#bytesReady
    """

  @abstract
  def bufferSize(self) -> int:
    """
    Qt's 'qsizetype QPlatformAudioSource::bufferSize() const', an abstract
    method: a class built on QPlatformAudioSource writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#bufferSize
    """

  @abstract
  def processedUSecs(self) -> int:
    """
    Qt's 'qint64 QPlatformAudioSource::processedUSecs() const', an abstract
    method: a class built on QPlatformAudioSource writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#processedUSecs
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elapsedTime.SET
  def _setElapsedTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QPlatformAudioSource::elapsedTime'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('elapsedTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QPlatformAudioSource::elapsedTime
    self.uglySide.call(
        'ritual_set_20QPlatformAudioSource11elapsedTime',
        self._valueOf(value),
    )

  @overload(int)
  @abstract
  def setBufferSize(self, value: int) -> None:
    """
    Qt's 'void QPlatformAudioSource::setBufferSize(qsizetype value)', an
    abstract method: a class built on QPlatformAudioSource writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#setBufferSize

    Parameters
    ----------

    value : int
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAudioDevice, QAudioFormat, QObject)
  @overload(QAudioDevice, QAudioFormat, NoneType)
  def __init__(
      self,
      device: QAudioDevice,
      format: QAudioFormat,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAudioSource::QPlatformAudioSource(QAudioDevice a0, const
    QAudioFormat &a1, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#QPlatformAudioSource

    Parameters
    ----------

    device : QAudioDevice
      Passed on as a value: Qt reads the C++ QAudioDevice, which stays
      Python's own.

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPlatformAudioSource::QPlatformAudioSource(QAudioDevice a0, const
    #      QAudioFormat &a1, QObject *parent)
    self._noteCreation(QPlatformAudioSource, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QPlatformAudioSourceC1E12QAudioDeviceRK12QAudioFormatP7'
        'QObject',
        self._valueOf(device), self._valueOf(format), self._addressOf(parent,
        'QObject'),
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

  @overload(QIODevice)
  @overload(NoneType)
  @abstract
  def start(self, device: Optional[QIODevice]) -> None:
    """
    Qt's 'void QPlatformAudioSource::start(QIODevice *device)', an abstract
    method: a class built on QPlatformAudioSource writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#start

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload()
  @abstract
  def start(self) -> Optional[QIODevice]:
    """
    Qt's 'QIODevice *QPlatformAudioSource::start()', an abstract method: a
    class built on QPlatformAudioSource writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#start

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QPlatformAudioSource::stop()', an abstract method: a class
    built on QPlatformAudioSource writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#stop
    """

  @abstract
  def reset(self) -> None:
    """
    Qt's 'void QPlatformAudioSource::reset()', an abstract method: a class
    built on QPlatformAudioSource writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#reset
    """

  @abstract
  def suspend(self) -> None:
    """
    Qt's 'void QPlatformAudioSource::suspend()', an abstract method: a class
    built on QPlatformAudioSource writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#suspend
    """

  @abstract
  def resume(self) -> None:
    """
    Qt's 'void QPlatformAudioSource::resume()', an abstract method: a class
    built on QPlatformAudioSource writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosource.html#resume
    """

  def hasCallbackAPI(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAudioSource::hasCallbackAPI()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosource.html#hasCallbackAPI
    """
    #  bool QPlatformAudioSource::hasCallbackAPI()
    ritual = 'ritual_ZN20QPlatformAudioSource14hasCallbackAPIEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlatformAudioSource14hasCallbackAPIEv'
    return self.uglySide.call(ritual)

  @staticmethod
  def nativePeriodFrames(*__, **_) -> Never:
    """
    Qt's 'std::optional<NativePeriodFrames>
    QPlatformAudioSource::nativePeriodFrames()': gives the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QPlatformAudioSource.nativePeriodFrames' has no cute function "
        "yet. Qt's 'std::optional<NativePeriodFrames> "
        "QPlatformAudioSource::nativePeriodFrames()': gives the enum "
        "'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be "
        "named here.")

  @staticmethod
  def setNativePeriodFrames(*__, **_) -> Never:
    """
    Qt's 'void QPlatformAudioSource::setNativePeriodFrames(std::
    optional<NativePeriodFrames> a0)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QPlatformAudioSource.setNativePeriodFrames' has no cute function "
        "yet. Qt's 'void "
        "QPlatformAudioSource::setNativePeriodFrames(std::optional<NativePer"
        "iodFrames> a0)': names the enum "
        "'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be "
        "named here.")
