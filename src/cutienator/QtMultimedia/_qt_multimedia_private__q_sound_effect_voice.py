"""
QtMultimediaPrivate::QSoundEffectVoice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qsoundeffectwithplayer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QSoundEffectVoice to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QtMultimediaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioFormat = WAIT['QAudioFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSoundEffectVoice(QtMultimediaPrivate.QRtAudioEngineVoice):
  """
  The cute side of Qt's QtMultimediaPrivate::QSoundEffectVoice: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QSoundEffectVoice.

  It is built on the cute 'QtMultimediaPrivate::QRtAudioEngineVoice', as Qt's
  QtMultimediaPrivate::QSoundEffectVoice is built on Qt's
  QtMultimediaPrivate::QRtAudioEngineVoice, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QSoundEffectVoice that has a
  ritual and that Python can call so far, 3 names in all: 'format',
  'loopsRemaining', 'clone'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtMultimediaPrivate::QSoundEffectVoice that Python can read are attributes,
  5 in all: 'm_totalFrames', 'm_engineFormat', 'm_volume', 'm_muted',
  'm_currentFrame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QSoundEffectVoice::~QSoundEffectVoice()': the
    destructor: Python never removes a C++
    QtMultimediaPrivate::QSoundEffectVoice.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 3 the compiler refuses its ritual as it
  would be written here; 1 takes or gives a number that is not equally wide
  on every system.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QSoundEffectVoice is created at the first
    use, not by 'QtMultimediaPrivate::QSoundEffectVoice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtMultimediaPrivate::QSoundEffectVoice.
  - Each name of Qt's QtMultimediaPrivate::QSoundEffectVoice that has no cute
    function yet, '__init__', 'playVoice', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QSoundEffectVoice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::QSoundEffectVoice, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_totalFrames = Field()
  m_engineFormat = Field()
  m_volume = Field()
  m_muted = Field()
  m_currentFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_totalFrames.GET
  def _getM_totalFrames(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectVoice::m_totalFrames'.
    """
    #  reads the data member const int
    #      QtMultimediaPrivate::QSoundEffectVoice::m_totalFrames
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate17QSoundEffectVoice13m_totalFrames',
    )

  @m_engineFormat.GET
  def _getM_engineFormat(self) -> QAudioFormat:
    """
    Reads Qt's data member 'QAudioFormat
    QtMultimediaPrivate::QSoundEffectVoice::m_engineFormat'.
    """
    #  reads the data member const QAudioFormat
    #      QtMultimediaPrivate::QSoundEffectVoice::m_engineFormat
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate17QSoundEffectVoice14m_engineForma'
        't',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  @m_volume.GET
  def _getM_volume(self) -> float:
    """
    Reads Qt's data member 'float
    QtMultimediaPrivate::QSoundEffectVoice::m_volume'.
    """
    #  reads the data member float
    #      QtMultimediaPrivate::QSoundEffectVoice::m_volume
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate17QSoundEffectVoice8m_volume',
    )

  @m_muted.GET
  def _getM_muted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectVoice::m_muted'.
    """
    #  reads the data member bool
    #      QtMultimediaPrivate::QSoundEffectVoice::m_muted
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate17QSoundEffectVoice7m_muted',
    )

  @m_currentFrame.GET
  def _getM_currentFrame(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectVoice::m_currentFrame'.
    """
    #  reads the data member int
    #      QtMultimediaPrivate::QSoundEffectVoice::m_currentFrame
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate17QSoundEffectVoice14m_currentFram'
        'e',
    )

  def loopsRemaining(self) -> int:
    """
    Calls Qt's 'int QtMultimediaPrivate::QSoundEffectVoice::loopsRemaining()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectvoice.html
    """
    #  int QtMultimediaPrivate::QSoundEffectVoice::loopsRemaining() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate17QSoundEffectVoice14loopsRemaining'
        'Ev',
    )

  @overload()
  @overload(QAudioFormat)
  @overload(NoneType)
  def clone(
      self,
      newEngineFormat: Optional[QAudioFormat] = None,
  ) -> Optional[QSoundEffectVoice]:
    """
    Calls Qt's 'std::shared_ptr<QSoundEffectVoice>
    QtMultimediaPrivate::QSoundEffectVoice::clone(std::optional<QAudioFormat>
    newEngineFormat) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectvoice.html#clone

    Parameters
    ----------

    newEngineFormat : Optional[QAudioFormat]
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own. None is passed on as no value. May be left out, as in Qt:
      it is then None.

    Returns
    -------

    Optional[QSoundEffectVoice]
      The cute object the
      std::shared_ptr<QtMultimediaPrivate::QSoundEffectVoice> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QSoundEffectVoice>
    #      QtMultimediaPrivate::QSoundEffectVoice::clone(std::
    #      optional<QAudioFormat> newEngineFormat) const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate17QSoundEffectVoice5cloneESt8option'
        'alI12QAudioFormatE',
        None if newEngineFormat is None else self._valueOf(newEngineFormat),
    )
    return QSoundEffectVoice._cuteShared(
        address,
        'QtMultimedia',
        (
            'QtMultimediaPrivate_QSoundEffectVoice__ssp_QtMultimediaPrivat'
            'e_QSoundEffectVoice'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_volume.SET
  def _setM_volume(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QtMultimediaPrivate::QSoundEffectVoice::m_volume'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_volume', value, int, float)
    #  writes the data member float
    #      QtMultimediaPrivate::QSoundEffectVoice::m_volume
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate17QSoundEffectVoice8m_volume',
        value,
    )

  @m_muted.SET
  def _setM_muted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtMultimediaPrivate::QSoundEffectVoice::m_muted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_muted', value, bool)
    #  writes the data member bool
    #      QtMultimediaPrivate::QSoundEffectVoice::m_muted
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate17QSoundEffectVoice7m_muted', value,
    )

  @m_currentFrame.SET
  def _setM_currentFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QtMultimediaPrivate::QSoundEffectVoice::m_currentFrame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentFrame', value, int)
    #  writes the data member int
    #      QtMultimediaPrivate::QSoundEffectVoice::m_currentFrame
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate17QSoundEffectVoice14m_currentFram'
        'e',
        value,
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
    Qt's 'QtMultimediaPrivate::QSoundEffectVoice::QSoundEffectVoice(VoiceId
    voiceId, std::shared_ptr<const QSample> sample, float volume, bool muted,
    int totalLoopCount, QAudioFormat engineFormat)': takes or gives a number
    that is not equally wide on every system: QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QSoundEffectVoice.__init__' has no cute "
        "function yet. Qt's "
        "'QtMultimediaPrivate::QSoundEffectVoice::QSoundEffectVoice(VoiceId "
        "voiceId, std::shared_ptr<const QSample> sample, float volume, bool "
        "muted, int totalLoopCount, QAudioFormat engineFormat)': takes or "
        "gives a number that is not equally wide on every system: "
        "QtMultimediaPrivate::VoiceId.")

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

  def format(self) -> QAudioFormat:
    """
    Calls Qt's 'const QAudioFormat
    &QtMultimediaPrivate::QSoundEffectVoice::format()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qsoundeffectvoice.html#format

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  const QAudioFormat &QtMultimediaPrivate::QSoundEffectVoice::format()
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate17QSoundEffectVoice6formatEv',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  @staticmethod
  def playVoice(*__, **_) -> Never:
    """
    Qt's 'qsizetype (QSpan<float>) noexcept __attribute__
    QtMultimediaPrivate::QSoundEffectVoice::playVoice(QSpan<float> a0)': the
    compiler refuses its ritual as it would be written here: template
    specialization requires 'template<>'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QSoundEffectVoice.playVoice' has no cute "
        "function yet. Qt's 'qsizetype (QSpan<float>) noexcept "
        "__attribute__ "
        "QtMultimediaPrivate::QSoundEffectVoice::playVoice(QSpan<float> "
        "a0)': the compiler refuses its ritual as it would be written here: "
        "template specialization requires 'template<>'.")
