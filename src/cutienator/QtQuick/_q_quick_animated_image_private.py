"""
QQuickAnimatedImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimatedimage_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickAnimatedImagePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMap
from . import QQuickAnimatedImage, QQuickImagePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QMovie
  from ..QtQml import QQmlEngine
  from . import QQuickPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMovie = WAIT['QMovie']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnimatedImagePrivate(QQuickImagePrivate):
  """
  The cute side of Qt's QQuickAnimatedImagePrivate: a plain Python object
  standing in front of one C++ QQuickAnimatedImagePrivate.

  It is built on the cute 'QQuickImagePrivate', as Qt's
  QQuickAnimatedImagePrivate is built on Qt's QQuickImagePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnimatedImagePrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func',
  'infoForCurrentFrame', 'setMovie', 'clearCache', 'handleLoopCompletion'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickAnimatedImagePrivate that Python can read are attributes, 12 in all:
  'speed', 'movie', 'presetCurrentFrame', 'frameMap', 'reply', 'playing',
  'paused', 'oldPlaying', 'finishBehavior', 'loops', 'currentLoop',
  'lastFrameNumber'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnimatedImage *QQuickAnimatedImagePrivate::q_func()
    const': takes in Python what 'QQuickAnimatedImage
    *QQuickAnimatedImagePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickAnimatedImagePrivate is created at the first use, not by
    'QQuickAnimatedImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnimatedImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimatedImagePrivate'

  #  A C++ QQuickAnimatedImagePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimatedImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimatedImagePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  speed = Field()
  movie = Field()
  presetCurrentFrame = Field()
  frameMap = Field()
  reply = Field()
  playing = Field()
  paused = Field()
  oldPlaying = Field()
  finishBehavior = Field()
  loops = Field()
  currentLoop = Field()
  lastFrameNumber = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @speed.GET
  def _getSpeed(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnimatedImagePrivate::speed'.
    """
    #  reads the data member qreal QQuickAnimatedImagePrivate::speed
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate5speed',
    )

  @movie.GET
  def _getMovie(self) -> Optional[QMovie]:
    """
    Reads Qt's data member 'QMovie * QQuickAnimatedImagePrivate::movie'.
    """
    #  reads the data member QMovie * QQuickAnimatedImagePrivate::movie
    address = self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate5movie',
    )
    from ..QtGui import QMovie
    return QMovie._cuteAt(address)

  @presetCurrentFrame.GET
  def _getPresetCurrentFrame(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickAnimatedImagePrivate::presetCurrentFrame'.
    """
    #  reads the data member int
    #      QQuickAnimatedImagePrivate::presetCurrentFrame
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate18presetCurrentFrame',
    )

  @frameMap.GET
  def _getFrameMap(self) -> QMap[int, QQuickPixmap]:
    """
    Reads Qt's data member 'QMap<int, QQuickPixmap *>
    QQuickAnimatedImagePrivate::frameMap' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickAnimatedImagePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QQuickPixmap *>
    #      QQuickAnimatedImagePrivate::frameMap
    address = self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate8frameMap',
    )
    from . import QQuickPixmap
    return QMap[int, QQuickPixmap]._cuteInside(address, self)

  @reply.GET
  def _getReply(self) -> Optional[QNetworkReply]:
    """
    Reads Qt's data member 'QNetworkReply *
    QQuickAnimatedImagePrivate::reply'.
    """
    #  reads the data member QNetworkReply *
    #      QQuickAnimatedImagePrivate::reply
    address = self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate5reply',
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @playing.GET
  def _getPlaying(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedImagePrivate::playing'.
    """
    #  reads the data member bool QQuickAnimatedImagePrivate::playing
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate7playing',
    )

  @paused.GET
  def _getPaused(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedImagePrivate::paused'.
    """
    #  reads the data member bool QQuickAnimatedImagePrivate::paused
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate6paused',
    )

  @oldPlaying.GET
  def _getOldPlaying(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAnimatedImagePrivate::oldPlaying'.
    """
    #  reads the data member bool QQuickAnimatedImagePrivate::oldPlaying
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate10oldPlaying',
    )

  @finishBehavior.GET
  def _getFinishBehavior(self) -> QQuickAnimatedImage.FinishBehavior:
    """
    Reads Qt's data member 'QQuickAnimatedImage::FinishBehavior
    QQuickAnimatedImagePrivate::finishBehavior'.
    """
    #  reads the data member QQuickAnimatedImage::FinishBehavior
    #      QQuickAnimatedImagePrivate::finishBehavior
    return QQuickAnimatedImage.FinishBehavior(self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate14finishBehavior',
    ))

  @loops.GET
  def _getLoops(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedImagePrivate::loops'.
    """
    #  reads the data member int QQuickAnimatedImagePrivate::loops
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate5loops',
    )

  @currentLoop.GET
  def _getCurrentLoop(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedImagePrivate::currentLoop'.
    """
    #  reads the data member int QQuickAnimatedImagePrivate::currentLoop
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate11currentLoop',
    )

  @lastFrameNumber.GET
  def _getLastFrameNumber(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatedImagePrivate::lastFrameNumber'.
    """
    #  reads the data member int QQuickAnimatedImagePrivate::lastFrameNumber
    return self.uglySide.call(
        'ritual_get_26QQuickAnimatedImagePrivate15lastFrameNumber',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @speed.SET
  def _setSpeed(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnimatedImagePrivate::speed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('speed', value, int, float)
    #  writes the data member qreal QQuickAnimatedImagePrivate::speed
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate5speed', value,
    )

  @movie.SET
  def _setMovie(self, value: QMovie) -> None:
    """
    Writes Qt's data member 'QMovie * QQuickAnimatedImagePrivate::movie'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMovie
    if not isinstance(value, (QMovie, NoneType)):
      raise TypeException('movie', value, QMovie, NoneType)
    #  writes the data member QMovie * QQuickAnimatedImagePrivate::movie
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate5movie',
        self._addressOf(value),
    )

  @presetCurrentFrame.SET
  def _setPresetCurrentFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickAnimatedImagePrivate::presetCurrentFrame'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('presetCurrentFrame', value, int)
    #  writes the data member int
    #      QQuickAnimatedImagePrivate::presetCurrentFrame
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate18presetCurrentFrame', value,
    )

  @frameMap.SET
  def _setFrameMap(self, value: QMap[int, QQuickPixmap]) -> None:
    """
    Writes Qt's data member 'QMap<int, QQuickPixmap *>
    QQuickAnimatedImagePrivate::frameMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickPixmap
    if isinstance(value, (list, tuple)):
      value = QMap[int, QQuickPixmap](value)
    if not isinstance(value, QMap[int, QQuickPixmap]):
      raise TypeException('frameMap', value, QMap[int, QQuickPixmap])
    #  writes the data member QMap<int, QQuickPixmap *>
    #      QQuickAnimatedImagePrivate::frameMap
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate8frameMap',
        self._valueOf(value),
    )

  @reply.SET
  def _setReply(self, value: QNetworkReply) -> None:
    """
    Writes Qt's data member 'QNetworkReply *
    QQuickAnimatedImagePrivate::reply'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkReply
    if not isinstance(value, (QNetworkReply, NoneType)):
      raise TypeException('reply', value, QNetworkReply, NoneType)
    #  writes the data member QNetworkReply *
    #      QQuickAnimatedImagePrivate::reply
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate5reply',
        self._addressOf(value),
    )

  @playing.SET
  def _setPlaying(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimatedImagePrivate::playing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('playing', value, bool)
    #  writes the data member bool QQuickAnimatedImagePrivate::playing
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate7playing', value,
    )

  @paused.SET
  def _setPaused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimatedImagePrivate::paused'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('paused', value, bool)
    #  writes the data member bool QQuickAnimatedImagePrivate::paused
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate6paused', value,
    )

  @oldPlaying.SET
  def _setOldPlaying(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAnimatedImagePrivate::oldPlaying'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('oldPlaying', value, bool)
    #  writes the data member bool QQuickAnimatedImagePrivate::oldPlaying
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate10oldPlaying', value,
    )

  @finishBehavior.SET
  def _setFinishBehavior(
      self,
      value: QQuickAnimatedImage.FinishBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QQuickAnimatedImage::FinishBehavior
    QQuickAnimatedImagePrivate::finishBehavior'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnimatedImage.FinishBehavior):
      raise TypeException(
          'finishBehavior', value, QQuickAnimatedImage.FinishBehavior)
    #  writes the data member QQuickAnimatedImage::FinishBehavior
    #      QQuickAnimatedImagePrivate::finishBehavior
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate14finishBehavior',
        value.value,
    )

  @loops.SET
  def _setLoops(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedImagePrivate::loops'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('loops', value, int)
    #  writes the data member int QQuickAnimatedImagePrivate::loops
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate5loops', value,
    )

  @currentLoop.SET
  def _setCurrentLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatedImagePrivate::currentLoop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentLoop', value, int)
    #  writes the data member int QQuickAnimatedImagePrivate::currentLoop
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate11currentLoop', value,
    )

  @lastFrameNumber.SET
  def _setLastFrameNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickAnimatedImagePrivate::lastFrameNumber'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastFrameNumber', value, int)
    #  writes the data member int QQuickAnimatedImagePrivate::lastFrameNumber
    self.uglySide.call(
        'ritual_set_26QQuickAnimatedImagePrivate15lastFrameNumber', value,
    )

  @overload(QMovie)
  @overload(NoneType)
  def setMovie(self, movie: Optional[QMovie]) -> None:
    """
    Calls Qt's 'void QQuickAnimatedImagePrivate::setMovie(QMovie *movie)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html#setMovie

    Parameters
    ----------

    movie : Optional[QMovie]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimatedImagePrivate::setMovie(QMovie *movie)
    self.uglySide.call(
        'ritual_ZN26QQuickAnimatedImagePrivate8setMovieEP6QMovie',
        self._addressOf(movie),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnimatedImagePrivate::QQuickAnimatedImagePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html
    """
    #  QQuickAnimatedImagePrivate::QQuickAnimatedImagePrivate()
    self._noteCreation(QQuickAnimatedImagePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickAnimatedImagePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAnimatedImage]:
    """
    Calls Qt's 'QQuickAnimatedImage *QQuickAnimatedImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnimatedImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnimatedImage *QQuickAnimatedImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQuickAnimatedImagePrivate6q_funcEv',
    )
    return QQuickAnimatedImage._cuteAt(address)

  @overload(QQmlEngine)
  @overload(NoneType)
  def infoForCurrentFrame(
      self,
      engine: Optional[QQmlEngine],
  ) -> Optional[QQuickPixmap]:
    """
    Calls Qt's 'QQuickPixmap
    *QQuickAnimatedImagePrivate::infoForCurrentFrame(QQmlEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPixmap
    #      *QQuickAnimatedImagePrivate::infoForCurrentFrame(QQmlEngine
    #      *engine)
    address = self.uglySide.call(
        'ritual_ZN26QQuickAnimatedImagePrivate19infoForCurrentFrameEP10QQml'
        'Engine',
        self._addressOf(engine),
    )
    from . import QQuickPixmap
    return QQuickPixmap._cuteAt(address)

  def clearCache(self) -> None:
    """
    Calls Qt's 'void QQuickAnimatedImagePrivate::clearCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html#clearCache
    """
    #  void QQuickAnimatedImagePrivate::clearCache()
    self.uglySide.call('ritual_ZN26QQuickAnimatedImagePrivate10clearCacheEv')

  def handleLoopCompletion(self) -> None:
    """
    Calls Qt's 'void QQuickAnimatedImagePrivate::handleLoopCompletion()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatedimageprivate.html
    """
    #  void QQuickAnimatedImagePrivate::handleLoopCompletion()
    self.uglySide.call(
        'ritual_ZN26QQuickAnimatedImagePrivate20handleLoopCompletionEv',
    )
