"""
QPlatformAudioDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformaudiodecoder_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlatformAudioDecoder to be private: it declares the class in a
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
from . import QAudioDecoder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice, QMetaObject, QUrl
  from . import QAudioBuffer, QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioFormat = WAIT['QAudioFormat']
  QIODevice = WAIT['QIODevice']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAudioDecoder(QObject):
  """
  The cute side of Qt's QPlatformAudioDecoder: a plain Python object standing
  in front of one C++ QPlatformAudioDecoder.

  It is built on the cute 'QObject', as Qt's QPlatformAudioDecoder is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformAudioDecoder that has a ritual and that
  Python can call so far, 27 names in all: 'metaObject', 'tr', 'source',
  'setSource', 'sourceDevice', 'setSourceDevice', 'start', 'stop',
  'audioFormat', 'setAudioFormat', 'read', 'bufferAvailable', 'position',
  'duration', 'formatChanged', 'sourceChanged', 'error', 'clearError',
  'bufferReady', 'bufferAvailableChanged', 'setIsDecoding', 'finished',
  'isDecoding', 'positionChanged', 'durationChanged', 'errorString',
  'canReadQrc'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QPlatformAudioDecoder that Python can read are
  attributes, 7 in all: 'q', 'm_duration', 'm_position', 'm_error',
  'm_errorString', 'm_isDecoding', 'm_bufferAvailable'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformAudioDecoder::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPlatformAudioDecoder::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QPlatformAudioDecoder::~QPlatformAudioDecoder()': the destructor:
    Python never removes a C++ QPlatformAudioDecoder.
  - Qt's 'writes the data member std::chrono::milliseconds
    QPlatformAudioDecoder::m_duration': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member std::chrono::milliseconds
    QPlatformAudioDecoder::m_position': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformAudioDecoder is created at the first use, not by
    'QPlatformAudioDecoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformAudioDecoder.
  - Qt tells when it has removed the C++ QPlatformAudioDecoder. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QPlatformAudioDecoder::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#tr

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
    #  QString QPlatformAudioDecoder::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN21QPlatformAudioDecoder2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformAudioDecoder'

  #  A C++ QPlatformAudioDecoder Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformAudioDecoder'

  #  The functions Qt calls itself that QPlatformAudioDecoder is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'source': (
          ('_ZNK21QPlatformAudioDecoder6sourceEv',
           ('address', 'value', 'QtCore:QUrl'),
           ()),
      ),
      'setSource': (
          ('_ZN21QPlatformAudioDecoder9setSourceERK4QUrl',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'sourceDevice': (
          ('_ZNK21QPlatformAudioDecoder12sourceDeviceEv',
           ('address', 'address', 'QtCore:QIODevice'),
           ()),
      ),
      'setSourceDevice': (
          ('_ZN21QPlatformAudioDecoder15setSourceDeviceEP9QIODevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
           )),
      ),
      'start': (
          ('_ZN21QPlatformAudioDecoder5startEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'stop': (
          ('_ZN21QPlatformAudioDecoder4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'audioFormat': (
          ('_ZNK21QPlatformAudioDecoder11audioFormatEv',
           ('address', 'value', 'QtMultimedia:QAudioFormat'),
           ()),
      ),
      'setAudioFormat': (
          ('_ZN21QPlatformAudioDecoder14setAudioFormatERK12QAudioFormat',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtMultimedia:QAudioFormat'),
           )),
      ),
      'read': (
          ('_ZN21QPlatformAudioDecoder4readEv',
           ('address', 'value', 'QtMultimedia:QAudioBuffer'),
           ()),
      ),
      'bufferAvailable': (
          ('_ZNK21QPlatformAudioDecoder15bufferAvailableEv',
           ('bool', 'number', ''),
           ()),
      ),
      'canReadQrc': (
          ('_ZNK21QPlatformAudioDecoder10canReadQrcEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformAudioDecoder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  m_duration = Field()
  m_position = Field()
  m_error = Field()
  m_errorString = Field()
  m_isDecoding = Field()
  m_bufferAvailable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QAudioDecoder]:
    """
    Reads Qt's data member 'QAudioDecoder * QPlatformAudioDecoder::q'.
    """
    #  reads the data member QAudioDecoder * QPlatformAudioDecoder::q
    address = self.uglySide.call('ritual_get_21QPlatformAudioDecoder1q')
    return QAudioDecoder._cuteAt(address)

  @m_duration.GET
  def _getM_duration(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QPlatformAudioDecoder::m_duration'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QPlatformAudioDecoder::m_duration
    return self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder10m_duration',
    )

  @m_position.GET
  def _getM_position(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QPlatformAudioDecoder::m_position'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QPlatformAudioDecoder::m_position
    return self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder10m_position',
    )

  @m_error.GET
  def _getM_error(self) -> QAudioDecoder.Error:
    """
    Reads Qt's data member 'QAudioDecoder::Error
    QPlatformAudioDecoder::m_error'.
    """
    #  reads the data member QAudioDecoder::Error
    #      QPlatformAudioDecoder::m_error
    return QAudioDecoder.Error(self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder7m_error',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QPlatformAudioDecoder::m_errorString'.
    """
    #  reads the data member QString QPlatformAudioDecoder::m_errorString
    return self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder13m_errorString',
    )

  @m_isDecoding.GET
  def _getM_isDecoding(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformAudioDecoder::m_isDecoding'.
    """
    #  reads the data member bool QPlatformAudioDecoder::m_isDecoding
    return self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder12m_isDecoding',
    )

  @m_bufferAvailable.GET
  def _getM_bufferAvailable(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformAudioDecoder::m_bufferAvailable'.
    """
    #  reads the data member bool QPlatformAudioDecoder::m_bufferAvailable
    return self.uglySide.call(
        'ritual_get_21QPlatformAudioDecoder17m_bufferAvailable',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformAudioDecoder::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformAudioDecoder::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QPlatformAudioDecoder10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def source(self) -> QUrl:
    """
    Qt's 'QUrl QPlatformAudioDecoder::source() const', an abstract method: a
    class built on QPlatformAudioDecoder writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """

  @abstract
  def sourceDevice(self) -> Optional[QIODevice]:
    """
    Qt's 'QIODevice *QPlatformAudioDecoder::sourceDevice() const', an
    abstract method: a class built on QPlatformAudioDecoder writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#sourceDevice

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def audioFormat(self) -> QAudioFormat:
    """
    Qt's 'QAudioFormat QPlatformAudioDecoder::audioFormat() const', an
    abstract method: a class built on QPlatformAudioDecoder writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#audioFormat

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """

  def bufferAvailable(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAudioDecoder::bufferAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#bufferAvailable
    """
    #  bool QPlatformAudioDecoder::bufferAvailable() const
    ritual = 'ritual_ZNK21QPlatformAudioDecoder15bufferAvailableEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QPlatformAudioDecoder15bufferAvailableEv'
    return self.uglySide.call(ritual)

  def position(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds QPlatformAudioDecoder::position()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#position

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QPlatformAudioDecoder::position() const
    return self.uglySide.call('ritual_ZNK21QPlatformAudioDecoder8positionEv')

  def duration(self) -> int:
    """
    Calls Qt's 'std::chrono::milliseconds QPlatformAudioDecoder::duration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#duration

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::milliseconds' says.
    """
    #  std::chrono::milliseconds QPlatformAudioDecoder::duration() const
    return self.uglySide.call('ritual_ZNK21QPlatformAudioDecoder8durationEv')

  def isDecoding(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAudioDecoder::isDecoding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#isDecoding
    """
    #  bool QPlatformAudioDecoder::isDecoding() const
    return self.uglySide.call(
        'ritual_ZNK21QPlatformAudioDecoder10isDecodingEv',
    )

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPlatformAudioDecoder::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlatformAudioDecoder::errorString() const
    return self.uglySide.call(
        'ritual_ZNK21QPlatformAudioDecoder11errorStringEv',
    )

  def canReadQrc(self) -> bool:
    """
    Calls Qt's 'bool QPlatformAudioDecoder::canReadQrc() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#canReadQrc
    """
    #  bool QPlatformAudioDecoder::canReadQrc() const
    ritual = 'ritual_ZNK21QPlatformAudioDecoder10canReadQrcEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QPlatformAudioDecoder10canReadQrcEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QAudioDecoder) -> None:
    """
    Writes Qt's data member 'QAudioDecoder * QPlatformAudioDecoder::q'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAudioDecoder, NoneType)):
      raise TypeException('q', value, QAudioDecoder, NoneType)
    #  writes the data member QAudioDecoder * QPlatformAudioDecoder::q
    self.uglySide.call(
        'ritual_set_21QPlatformAudioDecoder1q', self._addressOf(value),
    )

  @m_error.SET
  def _setM_error(self, value: QAudioDecoder.Error) -> None:
    """
    Writes Qt's data member 'QAudioDecoder::Error
    QPlatformAudioDecoder::m_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAudioDecoder.Error):
      raise TypeException('m_error', value, QAudioDecoder.Error)
    #  writes the data member QAudioDecoder::Error
    #      QPlatformAudioDecoder::m_error
    self.uglySide.call(
        'ritual_set_21QPlatformAudioDecoder7m_error', value.value,
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlatformAudioDecoder::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QPlatformAudioDecoder::m_errorString
    self.uglySide.call(
        'ritual_set_21QPlatformAudioDecoder13m_errorString', value,
    )

  @m_isDecoding.SET
  def _setM_isDecoding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformAudioDecoder::m_isDecoding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDecoding', value, bool)
    #  writes the data member bool QPlatformAudioDecoder::m_isDecoding
    self.uglySide.call(
        'ritual_set_21QPlatformAudioDecoder12m_isDecoding', value,
    )

  @m_bufferAvailable.SET
  def _setM_bufferAvailable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformAudioDecoder::m_bufferAvailable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bufferAvailable', value, bool)
    #  writes the data member bool QPlatformAudioDecoder::m_bufferAvailable
    self.uglySide.call(
        'ritual_set_21QPlatformAudioDecoder17m_bufferAvailable', value,
    )

  @overload(QUrl)
  @abstract
  def setSource(self, fileName: QUrl) -> None:
    """
    Qt's 'void QPlatformAudioDecoder::setSource(const QUrl &fileName)', an
    abstract method: a class built on QPlatformAudioDecoder writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#setSource

    Parameters
    ----------

    fileName : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """

  @overload(QIODevice)
  @overload(NoneType)
  @abstract
  def setSourceDevice(self, device: Optional[QIODevice]) -> None:
    """
    Qt's 'void QPlatformAudioDecoder::setSourceDevice(QIODevice *device)', an
    abstract method: a class built on QPlatformAudioDecoder writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#setSourceDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QAudioFormat)
  @abstract
  def setAudioFormat(self, format: QAudioFormat) -> None:
    """
    Qt's 'void QPlatformAudioDecoder::setAudioFormat(const QAudioFormat
    &format)', an abstract method: a class built on QPlatformAudioDecoder
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#setAudioFormat

    Parameters
    ----------

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.
    """

  @overload()
  @overload(bool)
  def setIsDecoding(self, running: bool = True) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::setIsDecoding(bool running)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#setIsDecoding

    Parameters
    ----------

    running : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QPlatformAudioDecoder::setIsDecoding(bool running)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder13setIsDecodingEb', running,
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

  @overload(QAudioDecoder)
  @overload(NoneType)
  def __init__(self, parent: Optional[QAudioDecoder]) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformAudioDecoder::QPlatformAudioDecoder(QAudioDecoder *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#QPlatformAudioDecoder

    Parameters
    ----------

    parent : Optional[QAudioDecoder]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPlatformAudioDecoder::QPlatformAudioDecoder(QAudioDecoder *parent)
    self._noteCreation(QPlatformAudioDecoder, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN21QPlatformAudioDecoderC1EP13QAudioDecoder',
        self._addressOf(parent),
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

  @abstract
  def start(self) -> None:
    """
    Qt's 'void QPlatformAudioDecoder::start()', an abstract method: a class
    built on QPlatformAudioDecoder writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#start
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QPlatformAudioDecoder::stop()', an abstract method: a class
    built on QPlatformAudioDecoder writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#stop
    """

  @abstract
  def read(self) -> QAudioBuffer:
    """
    Qt's 'QAudioBuffer QPlatformAudioDecoder::read()', an abstract method: a
    class built on QPlatformAudioDecoder writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#read

    Returns
    -------

    QAudioBuffer
      A new cute QAudioBuffer around the copy Qt gave back. Python owns it.
    """

  @overload(QAudioFormat)
  def formatChanged(self, format: QAudioFormat) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::formatChanged(const QAudioFormat
    &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#formatChanged

    Parameters
    ----------

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.
    """
    #  void QPlatformAudioDecoder::formatChanged(const QAudioFormat &format)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder13formatChangedERK12QAudioFormat',
        self._valueOf(format),
    )

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#sourceChanged
    """
    #  void QPlatformAudioDecoder::sourceChanged()
    self.uglySide.call('ritual_ZN21QPlatformAudioDecoder13sourceChangedEv')

  @overload(QAudioDecoder.Error, str)
  def error(self, error: QAudioDecoder.Error, errorString: str) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::error(QAudioDecoder::Error error,
    const QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#error

    Parameters
    ----------

    error : QAudioDecoder.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformAudioDecoder::error(QAudioDecoder::Error error, const
    #      QString &errorString)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder5errorEN13QAudioDecoder5ErrorERK7Q'
        'String',
        error.value, errorString,
    )

  @overload()
  def error(self) -> QAudioDecoder.Error:
    """
    Calls Qt's 'QAudioDecoder::Error QPlatformAudioDecoder::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformaudiodecoder.html#error

    Returns
    -------

    QAudioDecoder.Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QAudioDecoder.Error(number)' gives.
    """
    #  QAudioDecoder::Error QPlatformAudioDecoder::error() const
    return QAudioDecoder.Error(self.uglySide.call(
        'ritual_ZNK21QPlatformAudioDecoder5errorEv',
    ))

  def clearError(self) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::clearError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#clearError
    """
    #  void QPlatformAudioDecoder::clearError()
    self.uglySide.call('ritual_ZN21QPlatformAudioDecoder10clearErrorEv')

  def bufferReady(self) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::bufferReady()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#bufferReady
    """
    #  void QPlatformAudioDecoder::bufferReady()
    self.uglySide.call('ritual_ZN21QPlatformAudioDecoder11bufferReadyEv')

  @overload(bool)
  def bufferAvailableChanged(self, available: bool) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::bufferAvailableChanged(bool
    available)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#bufferAvailableChanged

    Parameters
    ----------

    available : bool
      Passed on as it is.
    """
    #  void QPlatformAudioDecoder::bufferAvailableChanged(bool available)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder22bufferAvailableChangedEb',
        available,
    )

  def finished(self) -> None:
    """
    Calls Qt's 'void QPlatformAudioDecoder::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#finished
    """
    #  void QPlatformAudioDecoder::finished()
    self.uglySide.call('ritual_ZN21QPlatformAudioDecoder8finishedEv')

  @overload(int)
  def positionChanged(self, position: int) -> None:
    """
    Calls Qt's 'void
    QPlatformAudioDecoder::positionChanged(std::chrono::milliseconds a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#positionChanged

    Parameters
    ----------

    position : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QPlatformAudioDecoder::positionChanged(std::chrono::milliseconds
    #      a0)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder15positionChangedENSt6chrono8durat'
        'ionIlSt5ratioILl1ELl1000EEEE',
        position,
    )

  @overload(int)
  def durationChanged(self, duration: int) -> None:
    """
    Calls Qt's 'void
    QPlatformAudioDecoder::durationChanged(std::chrono::milliseconds a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformaudiodecoder.html#durationChanged

    Parameters
    ----------

    duration : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::milliseconds' says. Passed on as it is.
    """
    #  void QPlatformAudioDecoder::durationChanged(std::chrono::milliseconds
    #      a0)
    self.uglySide.call(
        'ritual_ZN21QPlatformAudioDecoder15durationChangedENSt6chrono8durat'
        'ionIlSt5ratioILl1ELl1000EEEE',
        duration,
    )
