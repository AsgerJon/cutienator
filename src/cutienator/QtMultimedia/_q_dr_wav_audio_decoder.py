"""
QDrWavAudioDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdrawavaudiodecoder_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QDrWavAudioDecoder to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QPlatformAudioDecoder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QUrl
  from . import QAudioBuffer, QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioFormat = WAIT['QAudioFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDrWavAudioDecoder(QPlatformAudioDecoder):
  """
  The cute side of Qt's QDrWavAudioDecoder: a plain Python object standing in
  front of one C++ QDrWavAudioDecoder.

  It is built on the cute 'QPlatformAudioDecoder', as Qt's QDrWavAudioDecoder
  is built on Qt's QPlatformAudioDecoder, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDrWavAudioDecoder that has a ritual and that Python
  can call so far, 6 names in all: 'source', 'sourceDevice', 'audioFormat',
  'setAudioFormat', 'read', 'canReadQrc'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QDrWavAudioDecoder that Python can read are attributes, 4
  in all: 'm_source', 'm_sourceDevice', 'm_audioFormat', 'm_buffer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QDrWavAudioDecoder::onDecodeFinished(QDrWavDecodeResult a0,
    const std::atomic_bool &decodingStopped)': takes a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  7 of the 14 functions Qt declares: 4 leans on 'QDrWavAudioDecoder; 2 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 1 leans on 'QtMultimediaPrivate.

  What to expect
  --------------

  - The C++ QDrWavAudioDecoder is created at the first use, not by
    'QDrWavAudioDecoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDrWavAudioDecoder.
  - Qt tells when it has removed the C++ QDrWavAudioDecoder. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDrWavAudioDecoder that has no cute function yet,
    '__init__', 'loadAndDecodeFile', 'onDecodeFinished', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDrWavAudioDecoder'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDrWavAudioDecoder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_sourceDevice = Field()
  m_audioFormat = Field()
  m_buffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QDrWavAudioDecoder::m_source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QDrWavAudioDecoder. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QDrWavAudioDecoder::m_source
    address = self.uglySide.call('ritual_get_18QDrWavAudioDecoder8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_sourceDevice.GET
  def _getM_sourceDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QDrWavAudioDecoder::m_sourceDevice'.
    """
    #  reads the data member QIODevice * QDrWavAudioDecoder::m_sourceDevice
    address = self.uglySide.call(
        'ritual_get_18QDrWavAudioDecoder14m_sourceDevice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_audioFormat.GET
  def _getM_audioFormat(self) -> QAudioFormat:
    """
    Reads Qt's data member 'QAudioFormat QDrWavAudioDecoder::m_audioFormat'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDrWavAudioDecoder. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAudioFormat QDrWavAudioDecoder::m_audioFormat
    address = self.uglySide.call(
        'ritual_get_18QDrWavAudioDecoder13m_audioFormat',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteInside(address, self)

  @m_buffer.GET
  def _getM_buffer(self) -> QAudioBuffer:
    """
    Reads Qt's data member 'QAudioBuffer QDrWavAudioDecoder::m_buffer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDrWavAudioDecoder. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAudioBuffer QDrWavAudioDecoder::m_buffer
    address = self.uglySide.call('ritual_get_18QDrWavAudioDecoder8m_buffer')
    from . import QAudioBuffer
    return QAudioBuffer._cuteInside(address, self)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QDrWavAudioDecoder::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QDrWavAudioDecoder::source() const
    address = self.uglySide.call('ritual_ZNK18QDrWavAudioDecoder6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def sourceDevice(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QDrWavAudioDecoder::sourceDevice() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#sourceDevice

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QDrWavAudioDecoder::sourceDevice() const
    address = self.uglySide.call(
        'ritual_ZNK18QDrWavAudioDecoder12sourceDeviceEv',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def audioFormat(self) -> QAudioFormat:
    """
    Calls Qt's 'QAudioFormat QDrWavAudioDecoder::audioFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#audioFormat

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  QAudioFormat QDrWavAudioDecoder::audioFormat() const
    address = self.uglySide.call(
        'ritual_ZNK18QDrWavAudioDecoder11audioFormatEv',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  def canReadQrc(self) -> bool:
    """
    Calls Qt's 'bool QDrWavAudioDecoder::canReadQrc() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#canReadQrc
    """
    #  bool QDrWavAudioDecoder::canReadQrc() const
    return self.uglySide.call('ritual_ZNK18QDrWavAudioDecoder10canReadQrcEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QDrWavAudioDecoder::m_source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QDrWavAudioDecoder::m_source
    self.uglySide.call(
        'ritual_set_18QDrWavAudioDecoder8m_source', self._valueOf(value),
    )

  @m_sourceDevice.SET
  def _setM_sourceDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QDrWavAudioDecoder::m_sourceDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_sourceDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QDrWavAudioDecoder::m_sourceDevice
    self.uglySide.call(
        'ritual_set_18QDrWavAudioDecoder14m_sourceDevice',
        self._addressOf(value),
    )

  @m_audioFormat.SET
  def _setM_audioFormat(self, value: QAudioFormat) -> None:
    """
    Writes Qt's data member 'QAudioFormat QDrWavAudioDecoder::m_audioFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioFormat
    if not isinstance(value, QAudioFormat):
      raise TypeException('m_audioFormat', value, QAudioFormat)
    #  writes the data member QAudioFormat QDrWavAudioDecoder::m_audioFormat
    self.uglySide.call(
        'ritual_set_18QDrWavAudioDecoder13m_audioFormat',
        self._valueOf(value),
    )

  @m_buffer.SET
  def _setM_buffer(self, value: QAudioBuffer) -> None:
    """
    Writes Qt's data member 'QAudioBuffer QDrWavAudioDecoder::m_buffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioBuffer
    if not isinstance(value, QAudioBuffer):
      raise TypeException('m_buffer', value, QAudioBuffer)
    #  writes the data member QAudioBuffer QDrWavAudioDecoder::m_buffer
    self.uglySide.call(
        'ritual_set_18QDrWavAudioDecoder8m_buffer', self._valueOf(value),
    )

  @overload(QAudioFormat)
  def setAudioFormat(self, format: QAudioFormat) -> None:
    """
    Calls Qt's 'void QDrWavAudioDecoder::setAudioFormat(const QAudioFormat
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#setAudioFormat

    Parameters
    ----------

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.
    """
    #  void QDrWavAudioDecoder::setAudioFormat(const QAudioFormat &a0)
    self.uglySide.call(
        'ritual_ZN18QDrWavAudioDecoder14setAudioFormatERK12QAudioFormat',
        self._valueOf(format),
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
    Qt's 'QDrWavAudioDecoder::QDrWavAudioDecoder(QAudioDecoder *parent)':
    leans on 'QDrWavAudioDecoder::stop()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDrWavAudioDecoder.__init__' has no cute function yet. Qt's "
        "'QDrWavAudioDecoder::QDrWavAudioDecoder(QAudioDecoder *parent)': "
        "leans on 'QDrWavAudioDecoder::stop()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def read(self) -> QAudioBuffer:
    """
    Calls Qt's 'QAudioBuffer QDrWavAudioDecoder::read()'.

    Qt's own words: https://doc.qt.io/qt-6/qdrwavaudiodecoder.html#read

    Returns
    -------

    QAudioBuffer
      A new cute QAudioBuffer around the copy Qt gave back. Python owns it.
    """
    #  QAudioBuffer QDrWavAudioDecoder::read()
    address = self.uglySide.call('ritual_ZN18QDrWavAudioDecoder4readEv')
    from . import QAudioBuffer
    return QAudioBuffer._cuteOwning(address)

  @staticmethod
  def loadAndDecodeFile(*__, **_) -> Never:
    """
    Qt's 'QDrWavDecodeResult QDrWavAudioDecoder::loadAndDecodeFile(const QUrl
    &a0, QIODevice *a1, const QAudioFormat &a2,
    std::shared_ptr<std::atomic_bool> decodingStopped)': leans on
    'QtMultimediaPrivate::loadWaveAndDecodeData(QSpan<std::byte const,
    18446744073709551615ul>, QAudioFormat const&)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDrWavAudioDecoder.loadAndDecodeFile' has no cute function yet. "
        "Qt's 'QDrWavDecodeResult "
        "QDrWavAudioDecoder::loadAndDecodeFile(const QUrl &a0, QIODevice "
        "*a1, const QAudioFormat &a2, std::shared_ptr<std::atomic_bool> "
        "decodingStopped)': leans on "
        "'QtMultimediaPrivate::loadWaveAndDecodeData(QSpan<std::byte const, "
        "18446744073709551615ul>, QAudioFormat const&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def onDecodeFinished(*__, **_) -> Never:
    """
    Qt's 'void QDrWavAudioDecoder::onDecodeFinished(QDrWavDecodeResult a0,
    const std::atomic_bool &decodingStopped)': takes a type Python has no way
    to hand over yet.
    """
    raise NotImplementedError(
        "'QDrWavAudioDecoder.onDecodeFinished' has no cute function yet. "
        "Qt's 'void QDrWavAudioDecoder::onDecodeFinished(QDrWavDecodeResult "
        "a0, const std::atomic_bool &decodingStopped)': takes a type Python "
        "has no way to hand over yet.")
