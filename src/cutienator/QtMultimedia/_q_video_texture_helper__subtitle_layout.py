"""
QVideoTextureHelper::SubtitleLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QVideoTextureHelper::SubtitleLayout to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QSize
  from ..QtGui import QImage, QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SubtitleLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoTextureHelper::SubtitleLayout: a plain Python
  object standing in front of one C++ QVideoTextureHelper::SubtitleLayout.

  What exists
  -----------

  Every function of Qt's QVideoTextureHelper::SubtitleLayout that has a
  ritual and that Python can call so far, 3 names in all: 'update', 'draw',
  'toImage'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QVideoTextureHelper::SubtitleLayout that Python can read
  are attributes, 2 in all: 'videoSize', 'bounds'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QVideoTextureHelper::SubtitleLayout is created at the first use,
    not by 'QVideoTextureHelper::SubtitleLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVideoTextureHelper::SubtitleLayout.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoTextureHelper::SubtitleLayout'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoTextureHelper::SubtitleLayout, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  videoSize = Field()
  bounds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @videoSize.GET
  def _getVideoSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QVideoTextureHelper::SubtitleLayout::videoSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVideoTextureHelper::SubtitleLayout. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize
    #      QVideoTextureHelper::SubtitleLayout::videoSize
    address = self.uglySide.call(
        'ritual_get_19QVideoTextureHelper14SubtitleLayout9videoSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @bounds.GET
  def _getBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QVideoTextureHelper::SubtitleLayout::bounds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVideoTextureHelper::SubtitleLayout. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRectF
    #      QVideoTextureHelper::SubtitleLayout::bounds
    address = self.uglySide.call(
        'ritual_get_19QVideoTextureHelper14SubtitleLayout6bounds',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QVideoTextureHelper::SubtitleLayout::toImage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-subtitlelayout.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QVideoTextureHelper::SubtitleLayout::toImage() const
    address = self.uglySide.call(
        'ritual_ZNK19QVideoTextureHelper14SubtitleLayout7toImageEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @videoSize.SET
  def _setVideoSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QVideoTextureHelper::SubtitleLayout::videoSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('videoSize', value, QSize)
    #  writes the data member QSize
    #      QVideoTextureHelper::SubtitleLayout::videoSize
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper14SubtitleLayout9videoSize',
        self._valueOf(value),
    )

  @bounds.SET
  def _setBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QVideoTextureHelper::SubtitleLayout::bounds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('bounds', value, QRectF)
    #  writes the data member QRectF
    #      QVideoTextureHelper::SubtitleLayout::bounds
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper14SubtitleLayout6bounds',
        self._valueOf(value),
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
    'QVideoTextureHelper::SubtitleLayout::SubtitleLayout()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-subtitlelayout.html
    """
    #  QVideoTextureHelper::SubtitleLayout::SubtitleLayout()
    self._noteCreation(SubtitleLayout, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QVideoTextureHelper14SubtitleLayoutC1Ev'))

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

  @overload(QSize, str)
  def update(self, frameSize: QSize, text: str) -> bool:
    """
    Calls Qt's 'bool QVideoTextureHelper::SubtitleLayout::update(const QSize
    &frameSize, QString text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-subtitlelayout.html#update

    Parameters
    ----------

    frameSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QVideoTextureHelper::SubtitleLayout::update(const QSize
    #      &frameSize, QString text)
    return self.uglySide.call(
        'ritual_ZN19QVideoTextureHelper14SubtitleLayout6updateERK5QSize7QSt'
        'ring',
        self._valueOf(frameSize), text,
    )

  @overload(QPainter, QPointF)
  @overload(NoneType, QPointF)
  def draw(self, painter: Optional[QPainter], translate: QPointF) -> None:
    """
    Calls Qt's 'void QVideoTextureHelper::SubtitleLayout::draw(QPainter
    *painter, const QPointF &translate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-subtitlelayout.html#draw

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    translate : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QVideoTextureHelper::SubtitleLayout::draw(QPainter *painter,
    #      const QPointF &translate) const
    self.uglySide.call(
        'ritual_ZNK19QVideoTextureHelper14SubtitleLayout4drawEP8QPainterRK7'
        'QPointF',
        self._addressOf(painter), self._valueOf(translate, 'QPointF'),
    )
