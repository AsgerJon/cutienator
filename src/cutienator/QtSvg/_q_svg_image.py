"""
QSvgImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgImage to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSvgNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QImage, QPainter
  from . import QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgImage(QSvgNode):
  """
  The cute side of Qt's QSvgImage: a plain Python object standing in front of
  one C++ QSvgImage.

  It is built on the cute 'QSvgNode', as Qt's QSvgImage is built on Qt's
  QSvgNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgImage that has a ritual and that Python can call
  so far, 6 names in all: 'drawCommand', 'type', 'internalBounds', 'rect',
  'image', 'filename'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QSvgImage that Python can read are attributes, 3
  in all: 'm_filename', 'm_image', 'm_bounds'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgImage::~QSvgImage()': the destructor: Python never removes a
    C++ QSvgImage.

  What to expect
  --------------

  - The C++ QSvgImage is created at the first use, not by 'QSvgImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgImage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgImage'

  #  A C++ QSvgImage Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgImage'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgImage, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_filename = Field()
  m_image = Field()
  m_bounds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filename.GET
  def _getM_filename(self) -> str:
    """
    Reads Qt's data member 'QString QSvgImage::m_filename'.
    """
    #  reads the data member QString QSvgImage::m_filename
    return self.uglySide.call('ritual_get_9QSvgImage10m_filename')

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage QSvgImage::m_image' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgImage. It keeps this object alive while it is held.
    """
    #  reads the data member QImage QSvgImage::m_image
    address = self.uglySide.call('ritual_get_9QSvgImage7m_image')
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_bounds.GET
  def _getM_bounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgImage::m_bounds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgImage. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSvgImage::m_bounds
    address = self.uglySide.call('ritual_get_9QSvgImage8m_bounds')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgImage::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgImage::type() const
    ritual = 'ritual_ZNK9QSvgImage4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QSvgImage4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgImage::internalBounds(QPainter *p, QSvgExtraStates
    &states) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#internalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgImage::internalBounds(QPainter *p, QSvgExtraStates &states)
    #      const
    ritual = (
        'ritual_ZNK9QSvgImage14internalBoundsEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QSvgImage14internalBoundsEP8QPainterR15QSvgExtraS'
          'tates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgImage::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgImage::rect() const
    address = self.uglySide.call('ritual_ZNK9QSvgImage4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def image(self) -> QImage:
    """
    Calls Qt's 'const QImage &QSvgImage::image() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#image

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &QSvgImage::image() const
    address = self.uglySide.call('ritual_ZNK9QSvgImage5imageEv')
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def filename(self) -> str:
    """
    Calls Qt's 'QString QSvgImage::filename() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#filename

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgImage::filename() const
    return self.uglySide.call('ritual_ZNK9QSvgImage8filenameEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filename.SET
  def _setM_filename(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgImage::m_filename'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filename', value, str)
    #  writes the data member QString QSvgImage::m_filename
    self.uglySide.call('ritual_set_9QSvgImage10m_filename', value)

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QSvgImage::m_image'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage QSvgImage::m_image
    self.uglySide.call('ritual_set_9QSvgImage7m_image', self._valueOf(value))

  @m_bounds.SET
  def _setM_bounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgImage::m_bounds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_bounds', value, QRectF)
    #  writes the data member QRectF QSvgImage::m_bounds
    self.uglySide.call(
        'ritual_set_9QSvgImage8m_bounds', self._valueOf(value),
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

  @overload(QSvgNode, QImage, str, QRectF)
  @overload(NoneType, QImage, str, QRectF)
  def __init__(
      self,
      parent: Optional[QSvgNode],
      image: QImage,
      filename: str,
      bounds: QRectF,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgImage::QSvgImage(QSvgNode *parent,
    const QImage &image, const QString &filename, const QRectF &bounds)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#QSvgImage

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    filename : str
      Passed on as it is: a QString is made of it for the call.

    bounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  QSvgImage::QSvgImage(QSvgNode *parent, const QImage &image, const
    #      QString &filename, const QRectF &bounds)
    self._noteCreation(QSvgImage, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN9QSvgImageC1EP8QSvgNodeRK6QImageRK7QStringRK6QRectF',
        self._addressOf(parent), self._valueOf(image), filename,
        self._valueOf(bounds),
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def drawCommand(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgImage::drawCommand(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgimage.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgImage::drawCommand(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN9QSvgImage11drawCommandEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QSvgImage11drawCommandEP8QPainterR15QSvgExtraState'
          's')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
