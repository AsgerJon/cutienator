"""
QPlatformAudioSink binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiosystem_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlatformAudioSink to be private: it declares the class in a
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
from . import QtMultimediaPrivate, QPlatformAudioEndpointBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QMetaObject
  from . import QAudioDevice, QAudioFormat, QAudioSink
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioDevice = WAIT['QAudioDevice']
  QAudioFormat = WAIT['QAudioFormat']
  QAudioSink = WAIT['QAudioSink']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAudioSink(QPlatformAudioEndpointBase):
  """
  The cute side of Qt's QPlatformAudioSink: a plain Python object standing in
  front of one C++ QPlatformAudioSink.

  It is built on the cute 'QPlatformAudioEndpointBase', as Qt's
  QPlatformAudioSink is built on Qt's QPlatformAudioEndpointBase, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformAudioSink that has a ritual and that Python
  can call so far, 14 names in all: 'metaObject', 'tr', 'start', 'stop',
  'reset', 'suspend', 'resume', 'bytesFree', 'setBufferSize', 'bufferSize',
  'processedUSecs', 'hasCallbackAPI', 'get', 'setRole'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPlatformAudioSink that Python can read are attributes, 1 in all:
  'elapsedTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformAudioSink::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QPlatformAudioSink::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QPlatformAudioSink::~QPlatformAudioSink()': the destructor: Python
    never removes a C++ QPlatformAudioSink.
  - Qt's 'void QPlatformAudioSink::setNativePeriodFrames(std::
    optional<NativePeriodFrames> a0)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'std::optional<NativePeriodFrames>
    QPlatformAudioSink::nativePeriodFrames()': gives the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'void QPlatformAudioSink::start(AudioCallback &&a0)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformAudioSink is created at the first use, not by
    'QPlatformAudioSink(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformAudioSink.
  - Qt tells when it has removed the C++ QPlatformAudioSink. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPlatformAudioSink that has no cute function yet,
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
    Calls Qt's 'QString QPlatformAudioSink::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#tr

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
    #  QString QPlatformAudioSink::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QPlatformAudioSink2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QAudioSink)
  def get(sink: QAudioSink) -> Optional[QPlatformAudioSink]:
    """
    Calls Qt's 'QPlatformAudioSink *QPlatformAudioSink::get(const QAudioSink
    &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#get

    Parameters
    ----------

    sink : QAudioSink
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QPlatformAudioSink]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformAudioSink *QPlatformAudioSink::get(const QAudioSink &a0)
    address = Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QPlatformAudioSink3getERK10QAudioSink',
        CuteMixin._addressOf(sink),
    )
    return QPlatformAudioSink._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformAudioSink'

  #  A C++ QPlatformAudioSink Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformAudioSink'

  #  The functions Qt calls itself that QPlatformAudioSink is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'setNativePeriodFrames': (
          'void '
          'QPlatformAudioSink::setNativePeriodFrames(std::optional<NativePe'
          'riodFrames>)',
      ),
      'nativePeriodFrames': (
          'std::optional<NativePeriodFrames> '
          'QPlatformAudioSink::nativePeriodFrames()',
      ),
  }

  #  The functions Qt calls itself that QPlatformAudioSink is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'start': (
          ('_ZN18QPlatformAudioSink5startEP9QIODevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
           )),
          ('_ZN18QPlatformAudioSink5startEv',
           ('address', 'address', 'QtCore:QIODevice'),
           ()),
      ),
      'stop': (
          ('_ZN18QPlatformAudioSink4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'reset': (
          ('_ZN18QPlatformAudioSink5resetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'suspend': (
          ('_ZN18QPlatformAudioSink7suspendEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resume': (
          ('_ZN18QPlatformAudioSink6resumeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'bytesFree': (
          ('_ZNK18QPlatformAudioSink9bytesFreeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'setBufferSize': (
          ('_ZN18QPlatformAudioSink13setBufferSizeEx',
           ('nothing', 'nothing', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'bufferSize': (
          ('_ZNK18QPlatformAudioSink10bufferSizeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'processedUSecs': (
          ('_ZNK18QPlatformAudioSink14processedUSecsEv',
           ('long long', 'number', ''),
           ()),
      ),
      'hasCallbackAPI': (
          ('_ZN18QPlatformAudioSink14hasCallbackAPIEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setRole': (
          ('_ZN18QPlatformAudioSink7setRoleEN19QtMultimediaPrivate17AudioEn'
           'dpointRoleE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum',
                'QtMultimedia:QPlatformAudioSink.AudioEndpointRole'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformAudioSink, each read and written by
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
    Reads Qt's data member 'QElapsedTimer QPlatformAudioSink::elapsedTime' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlatformAudioSink. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QPlatformAudioSink::elapsedTime
    address = self.uglySide.call(
        'ritual_get_18QPlatformAudioSink11elapsedTime',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformAudioSink::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformAudioSink::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QPlatformAudioSink10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def bytesFree(self) -> int:
    """
    Qt's 'qsizetype QPlatformAudioSink::bytesFree() const', an abstract
    method: a class built on QPlatformAudioSink writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#bytesFree
    """

  @abstract
  def bufferSize(self) -> int:
    """
    Qt's 'qsizetype QPlatformAudioSink::bufferSize() const', an abstract
    method: a class built on QPlatformAudioSink writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#bufferSize
    """

  @abstract
  def processedUSecs(self) -> int:
    """
    Qt's 'qint64 QPlatformAudioSink::processedUSecs() const', an abstract
    method: a class built on QPlatformAudioSink writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosink.html#processedUSecs
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elapsedTime.SET
  def _setElapsedTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QPlatformAudioSink::elapsedTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('elapsedTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QPlatformAudioSink::elapsedTime
    self.uglySide.call(
        'ritual_set_18QPlatformAudioSink11elapsedTime', self._valueOf(value),
    )

  @overload(int)
  @abstract
  def setBufferSize(self, value: int) -> None:
    """
    Qt's 'void QPlatformAudioSink::setBufferSize(qsizetype value)', an
    abstract method: a class built on QPlatformAudioSink writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosink.html#setBufferSize

    Parameters
    ----------

    value : int
      Passed on as it is.
    """

  @overload(QtMultimediaPrivate.AudioEndpointRole)
  def setRole(self, a0: QtMultimediaPrivate.AudioEndpointRole) -> None:
    """
    Calls Qt's 'void QPlatformAudioSink::setRole(AudioEndpointRole a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#setRole

    Parameters
    ----------

    a0 : QtMultimediaPrivate.AudioEndpointRole
      Passed on as its number.
    """
    #  void QPlatformAudioSink::setRole(AudioEndpointRole a0)
    ritual = (
        'ritual_ZN18QPlatformAudioSink7setRoleEN19QtMultimediaPrivate17Audi'
        'oEndpointRoleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QPlatformAudioSink7setRoleEN19QtMultimediaPrivate'
          '17AudioEndpointRoleE')
    self.uglySide.call(ritual, a0.value)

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
    'QPlatformAudioSink::QPlatformAudioSink(QAudioDevice a0, const
    QAudioFormat &a1, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosink.html#QPlatformAudioSink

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
    #  QPlatformAudioSink::QPlatformAudioSink(QAudioDevice a0, const
    #      QAudioFormat &a1, QObject *parent)
    self._noteCreation(QPlatformAudioSink, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QPlatformAudioSinkC1E12QAudioDeviceRK12QAudioFormatP7QO'
        'bject',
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
    Qt's 'void QPlatformAudioSink::start(QIODevice *device)', an abstract
    method: a class built on QPlatformAudioSink writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#start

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
    Qt's 'QIODevice *QPlatformAudioSink::start()', an abstract method: a
    class built on QPlatformAudioSink writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#start

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QPlatformAudioSink::stop()', an abstract method: a class built
    on QPlatformAudioSink writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#stop
    """

  @abstract
  def reset(self) -> None:
    """
    Qt's 'void QPlatformAudioSink::reset()', an abstract method: a class
    built on QPlatformAudioSink writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#reset
    """

  @abstract
  def suspend(self) -> None:
    """
    Qt's 'void QPlatformAudioSink::suspend()', an abstract method: a class
    built on QPlatformAudioSink writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#suspend
    """

  @abstract
  def resume(self) -> None:
    """
    Qt's 'void QPlatformAudioSink::resume()', an abstract method: a class
    built on QPlatformAudioSink writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiosink.html#resume
    """

  def hasCallbackAPI(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAudioSink::hasCallbackAPI()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiosink.html#hasCallbackAPI
    """
    #  bool QPlatformAudioSink::hasCallbackAPI()
    ritual = 'ritual_ZN18QPlatformAudioSink14hasCallbackAPIEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QPlatformAudioSink14hasCallbackAPIEv'
    return self.uglySide.call(ritual)

  @staticmethod
  def nativePeriodFrames(*__, **_) -> Never:
    """
    Qt's 'std::optional<NativePeriodFrames>
    QPlatformAudioSink::nativePeriodFrames()': gives the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QPlatformAudioSink.nativePeriodFrames' has no cute function yet. "
        "Qt's 'std::optional<NativePeriodFrames> "
        "QPlatformAudioSink::nativePeriodFrames()': gives the enum "
        "'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be "
        "named here.")

  @staticmethod
  def setNativePeriodFrames(*__, **_) -> Never:
    """
    Qt's 'void QPlatformAudioSink::setNativePeriodFrames(std::
    optional<NativePeriodFrames> a0)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QPlatformAudioSink.setNativePeriodFrames' has no cute function "
        "yet. Qt's 'void "
        "QPlatformAudioSink::setNativePeriodFrames(std::optional<NativePerio"
        "dFrames> a0)': names the enum "
        "'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be "
        "named here.")
