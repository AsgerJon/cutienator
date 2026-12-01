"""
QtMultimediaPrivate::QRtAudioEngineVoice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QRtAudioEngineVoice to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QAudioFormat


class QRtAudioEngineVoice(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QRtAudioEngineVoice: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QRtAudioEngineVoice.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QRtAudioEngineVoice that has a
  ritual and that Python can call so far, 1 name in all: 'format'. None can
  be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QRtAudioEngineVoice::~QRtAudioEngineVoice()':
    the destructor: Python never removes a C++
    QtMultimediaPrivate::QRtAudioEngineVoice.

  What has no ritual
  ------------------

  8 of the 10 functions Qt declares: 4 forbidden; 2 the compiler refuses its
  ritual as it would be written here; 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open; 1 takes or gives a number that is not equally wide on every
  system.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QRtAudioEngineVoice is created at the first
    use, not by 'QtMultimediaPrivate::QRtAudioEngineVoice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtMultimediaPrivate::QRtAudioEngineVoice.
  - Each name of Qt's QtMultimediaPrivate::QRtAudioEngineVoice that has no
    cute function yet, '__init__', 'isActive', 'play', 'voiceId', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngineVoice'

  #  A C++ QtMultimediaPrivate::QRtAudioEngineVoice Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtMultimediaPrivate_QRtAudioEngineVoice'

  #  The functions Qt calls itself that
  #  QtMultimediaPrivate::QRtAudioEngineVoice is the first to declare and
  #  that cannot be handed to Python yet, each as Qt declares it. A class of
  #  a program that writes one of them anew is refused, since Qt would never
  #  call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'play': (
          'VoicePlayResult (QSpan<float>) noexcept __attribute__ '
          'QtMultimediaPrivate::QRtAudioEngineVoice::play((nonblocking))',
      ),
      'isActive': (
          'bool () noexcept __attribute__ '
          'QtMultimediaPrivate::QRtAudioEngineVoice::isActive((nonblocking)'
          ')',
      ),
  }

  #  The functions Qt calls itself that
  #  QtMultimediaPrivate::QRtAudioEngineVoice is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'format': (
          ('_ZN19QtMultimediaPrivate19QRtAudioEngineVoice6formatEv',
           ('address', 'value', 'QtMultimedia:QAudioFormat'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Qt's
    'QtMultimediaPrivate::QRtAudioEngineVoice::QRtAudioEngineVoice(VoiceId
    id)': the class is abstract, so C++ cannot make one, and the C++ class of
    ours does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngineVoice.__init__' has no cute "
        "function yet. Qt's "
        "'QtMultimediaPrivate::QRtAudioEngineVoice::QRtAudioEngineVoice(Voic"
        "eId id)': the class is abstract, so C++ cannot make one, and the "
        "C++ class of ours does not fill in every function it leaves open.")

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
    &QtMultimediaPrivate::QRtAudioEngineVoice::format()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioenginevoice.html

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  const QAudioFormat &QtMultimediaPrivate::QRtAudioEngineVoice::format()
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate19QRtAudioEngineVoice6formatEv',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  @staticmethod
  def isActive(*__, **_) -> Never:
    """
    Qt's 'bool () noexcept __attribute__
    QtMultimediaPrivate::QRtAudioEngineVoice::isActive()': the compiler
    refuses its ritual as it would be written here: expected unqualified-id.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngineVoice.isActive' has no cute "
        "function yet. Qt's 'bool () noexcept __attribute__ "
        "QtMultimediaPrivate::QRtAudioEngineVoice::isActive()': the "
        "compiler refuses its ritual as it would be written here: expected "
        "unqualified-id.")

  @staticmethod
  def play(*__, **_) -> Never:
    """
    Qt's 'VoicePlayResult (QSpan<float>) noexcept __attribute__
    QtMultimediaPrivate::QRtAudioEngineVoice::play(QSpan<float> a0)': the
    compiler refuses its ritual as it would be written here: template
    specialization requires 'template<>'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngineVoice.play' has no cute "
        "function yet. Qt's 'VoicePlayResult (QSpan<float>) noexcept "
        "__attribute__ "
        "QtMultimediaPrivate::QRtAudioEngineVoice::play(QSpan<float> a0)': "
        "the compiler refuses its ritual as it would be written here: "
        "template specialization requires 'template<>'.")

  @staticmethod
  def voiceId(*__, **_) -> Never:
    """
    Qt's 'VoiceId QtMultimediaPrivate::QRtAudioEngineVoice::voiceId() const':
    takes or gives a number that is not equally wide on every system:
    QtMultimediaPrivate::QRtAudioEngineVoice::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngineVoice.voiceId' has no cute "
        "function yet. Qt's 'VoiceId "
        "QtMultimediaPrivate::QRtAudioEngineVoice::voiceId() const': takes "
        "or gives a number that is not equally wide on every system: "
        "QtMultimediaPrivate::QRtAudioEngineVoice::VoiceId.")
