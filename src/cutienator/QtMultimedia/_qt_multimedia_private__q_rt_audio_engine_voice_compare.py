"""
QtMultimediaPrivate::QRtAudioEngineVoiceCompare binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qrtaudioengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QRtAudioEngineVoiceCompare to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QRtAudioEngineVoiceCompare(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QRtAudioEngineVoiceCompare: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::QRtAudioEngineVoiceCompare.

  C++ hands a QtMultimediaPrivate::QRtAudioEngineVoiceCompare around as a
  copy, so every C++ QtMultimediaPrivate::QRtAudioEngineVoiceCompare behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QRtAudioEngineVoiceCompare yet. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'uint64_t
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const
    QRtAudioEngineVoice &arg)': names
    'QtMultimediaPrivate::QRtAudioEngineVoice', which has no cute class yet.
  - Qt's 'uint64_t
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const
    std::shared_ptr<QRtAudioEngineVoice> &arg)': names
    'std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>', which has no
    cute class yet.
  - Qt's 'QtMultimediaPrivate::QRtAudioEngineVoiceCompare::
    ~QRtAudioEngineVoiceCompare()': the destructor: Python removes its C++
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare by it, and has no other
    use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 a template; 1 takes or gives a number
  that is not equally wide on every system.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QRtAudioEngineVoiceCompare is created at the
    first use, not by 'QtMultimediaPrivate::QRtAudioEngineVoiceCompare(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QRtAudioEngineVoiceCompare back
    gives a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare.
  - Each name of Qt's QtMultimediaPrivate::QRtAudioEngineVoiceCompare that
    has no cute function yet, 'getId', holds a function that raises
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
  __qt_class__ = 'QtMultimediaPrivate::QRtAudioEngineVoiceCompare'

  #  Qt's '~QtMultimediaPrivate::QRtAudioEngineVoiceCompare()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMultimediaPrivate::QRtAudioEngineVoiceCompare behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate26QRtAudioEngineVoiceCompareD1Ev')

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

  def __copy__(self) -> QRtAudioEngineVoiceCompare:
    """
    Gives a new QtMultimediaPrivate::QRtAudioEngineVoiceCompare made by Qt's
    copy constructor: a C++ QtMultimediaPrivate::QRtAudioEngineVoiceCompare
    of its own, which Python owns, holding what this one holds.
    """
    return QRtAudioEngineVoiceCompare(self)

  def __deepcopy__(self, memo: dict) -> QRtAudioEngineVoiceCompare:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QRtAudioEngineVoiceCompare whole."""
    return QRtAudioEngineVoiceCompare(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QRtAudioEngineVoiceCompare::
    QRtAudioEngineVoiceCompare()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioenginevoicecompare.html
    """
    #  QtMultimediaPrivate::QRtAudioEngineVoiceCompare::
    #      QRtAudioEngineVoiceCompare()
    self._noteCreation(QRtAudioEngineVoiceCompare, lambda: Rituals.call(
        'ritual_ZN19QtMultimediaPrivate26QRtAudioEngineVoiceCompareC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRtAudioEngineVoiceCompare) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QRtAudioEngineVoiceCompare::
    QRtAudioEngineVoiceCompare(const
    QtMultimediaPrivate::QRtAudioEngineVoiceCompare &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qrtaudioenginevoicecompare.html

    Parameters
    ----------

    other : QRtAudioEngineVoiceCompare
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QRtAudioEngineVoiceCompare, which stays Python's
      own.
    """
    #  QtMultimediaPrivate::QRtAudioEngineVoiceCompare::
    #      QRtAudioEngineVoiceCompare(const
    #      QtMultimediaPrivate::QRtAudioEngineVoiceCompare &other)
    self._noteCreation(QRtAudioEngineVoiceCompare, lambda: Rituals.call(
        'ritual_ZN19QtMultimediaPrivate26QRtAudioEngineVoiceCompareC1ERKS0_',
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

  @staticmethod
  def getId(*__, **_) -> Never:
    """
    - Qt's 'uint64_t
      QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const
      QRtAudioEngineVoice &arg)': names
      'QtMultimediaPrivate::QRtAudioEngineVoice', which has no cute class
      yet.
    - Qt's 'uint64_t
      QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const
      std::shared_ptr<QRtAudioEngineVoice> &arg)': names
      'std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>', which has
      no cute class yet.
    - Qt's 'uint64_t
      QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(VoiceId arg)':
      takes or gives a number that is not equally wide on every system:
      QtMultimediaPrivate::VoiceId.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QRtAudioEngineVoiceCompare.getId' has no cute "
        "function yet. Qt's 'uint64_t "
        "QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const "
        "QRtAudioEngineVoice &arg)': names "
        "'QtMultimediaPrivate::QRtAudioEngineVoice', which has no cute "
        "class yet. Qt's 'uint64_t "
        "QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(const "
        "std::shared_ptr<QRtAudioEngineVoice> &arg)': names "
        "'std::shared_ptr<QtMultimediaPrivate::QRtAudioEngineVoice>', which "
        "has no cute class yet. Qt's 'uint64_t "
        "QtMultimediaPrivate::QRtAudioEngineVoiceCompare::getId(VoiceId "
        "arg)': takes or gives a number that is not equally wide on every "
        "system: QtMultimediaPrivate::VoiceId.")
