"""
QAudioBufferOutputPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiobufferoutput_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAudioBufferOutputPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAudioBufferOutput, QAudioFormat, QMediaPlayer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioBufferOutput = WAIT['QAudioBufferOutput']
  QAudioFormat = WAIT['QAudioFormat']
  QMediaPlayer = WAIT['QMediaPlayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAudioBufferOutputPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAudioBufferOutputPrivate: a plain Python object
  standing in front of one C++ QAudioBufferOutputPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAudioBufferOutputPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioBufferOutputPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'exchangeMediaPlayer'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAudioBufferOutputPrivate that Python can read are attributes, 2 in all:
  'format', 'mediaPlayer'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QAudioBufferOutputPrivate is created at the first use, not by
    'QAudioBufferOutputPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioBufferOutputPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAudioBufferOutput, QMediaPlayer)
  @overload(QAudioBufferOutput, NoneType)
  def exchangeMediaPlayer(
      output: QAudioBufferOutput,
      player: Optional[QMediaPlayer],
  ) -> Optional[QMediaPlayer]:
    """
    Calls Qt's 'QMediaPlayer
    *QAudioBufferOutputPrivate::exchangeMediaPlayer(QAudioBufferOutput
    &output, QMediaPlayer *player)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiobufferoutputprivate.html#exchangeMediaPlayer

    Parameters
    ----------

    output : QAudioBufferOutput
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    player : Optional[QMediaPlayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMediaPlayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMediaPlayer
    #      *QAudioBufferOutputPrivate::exchangeMediaPlayer(QAudioBufferOutput
    #      &output, QMediaPlayer *player)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN25QAudioBufferOutputPrivate19exchangeMediaPlayerER18QAudi'
        'oBufferOutputP12QMediaPlayer',
        CuteMixin._addressOf(output), CuteMixin._addressOf(player),
    )
    from . import QMediaPlayer
    return QMediaPlayer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAudioBufferOutputPrivate'

  #  A C++ QAudioBufferOutputPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioBufferOutputPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioBufferOutputPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  format = Field()
  mediaPlayer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> QAudioFormat:
    """
    Reads Qt's data member 'QAudioFormat QAudioBufferOutputPrivate::format'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAudioBufferOutputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAudioFormat QAudioBufferOutputPrivate::format
    address = self.uglySide.call(
        'ritual_get_25QAudioBufferOutputPrivate6format',
    )
    from . import QAudioFormat
    return QAudioFormat._cuteInside(address, self)

  @mediaPlayer.GET
  def _getMediaPlayer(self) -> Optional[QMediaPlayer]:
    """
    Reads Qt's data member 'QMediaPlayer *
    QAudioBufferOutputPrivate::mediaPlayer'.
    """
    #  reads the data member QMediaPlayer *
    #      QAudioBufferOutputPrivate::mediaPlayer
    address = self.uglySide.call(
        'ritual_get_25QAudioBufferOutputPrivate11mediaPlayer',
    )
    from . import QMediaPlayer
    return QMediaPlayer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: QAudioFormat) -> None:
    """
    Writes Qt's data member 'QAudioFormat QAudioBufferOutputPrivate::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAudioFormat
    if not isinstance(value, QAudioFormat):
      raise TypeException('format', value, QAudioFormat)
    #  writes the data member QAudioFormat QAudioBufferOutputPrivate::format
    self.uglySide.call(
        'ritual_set_25QAudioBufferOutputPrivate6format',
        self._valueOf(value),
    )

  @mediaPlayer.SET
  def _setMediaPlayer(self, value: QMediaPlayer) -> None:
    """
    Writes Qt's data member 'QMediaPlayer *
    QAudioBufferOutputPrivate::mediaPlayer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMediaPlayer
    if not isinstance(value, (QMediaPlayer, NoneType)):
      raise TypeException('mediaPlayer', value, QMediaPlayer, NoneType)
    #  writes the data member QMediaPlayer *
    #      QAudioBufferOutputPrivate::mediaPlayer
    self.uglySide.call(
        'ritual_set_25QAudioBufferOutputPrivate11mediaPlayer',
        self._addressOf(value),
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

  @overload()
  @overload(QAudioFormat)
  def __init__(self, format: Optional[QAudioFormat] = None) -> None:
    """
    Notes what was given, for Qt's
    'QAudioBufferOutputPrivate::QAudioBufferOutputPrivate(const QAudioFormat
    &format)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiobufferoutputprivate.html

    Parameters
    ----------

    format : Optional[QAudioFormat]
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QAudioFormat()' is then
      passed on.
    """
    #  QAudioBufferOutputPrivate::QAudioBufferOutputPrivate(const
    #      QAudioFormat &format)
    if format is None:
      from . import QAudioFormat
      format = QAudioFormat()
    self._noteCreation(QAudioBufferOutputPrivate, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN25QAudioBufferOutputPrivateC1ERK12QAudioFormat',
        self._valueOf(format),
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
