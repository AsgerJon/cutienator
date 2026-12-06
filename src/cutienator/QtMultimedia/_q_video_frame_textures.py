"""
QVideoFrameTextures binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qhwvideobuffer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QVideoFrameTextures to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiTexture
  from . import QVideoFrame, QVideoFrameTexturesHandles
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVideoFrame = WAIT['QVideoFrame']


class QVideoFrameTextures(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoFrameTextures: a plain Python object standing
  in front of one C++ QVideoFrameTextures.

  What exists
  -----------

  Every function of Qt's QVideoFrameTextures that has a ritual and that
  Python can call so far, 4 names in all: 'texture', 'onFrameEndInvoked',
  'takeHandles', 'setSourceFrame'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QVideoFrameTextures that Python can
  read are attributes, 1 in all: 'm_sourceFrame'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoFrameTextures::~QVideoFrameTextures()': the destructor:
    Python never removes a C++ QVideoFrameTextures.

  What to expect
  --------------

  - The C++ QVideoFrameTextures is created at the first use, not by
    'QVideoFrameTextures(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVideoFrameTextures.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoFrameTextures'

  #  A C++ QVideoFrameTextures Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVideoFrameTextures'

  #  The functions Qt calls itself that QVideoFrameTextures is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'takeHandles': (
          'QVideoFrameTexturesHandlesUPtr '
          'QVideoFrameTextures::takeHandles()',
      ),
  }

  #  The functions Qt calls itself that QVideoFrameTextures is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'texture': (
          ('_ZNK19QVideoFrameTextures7textureEj',
           ('address', 'address', 'QtGui:QRhiTexture'),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'onFrameEndInvoked': (
          ('_ZN19QVideoFrameTextures17onFrameEndInvokedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoFrameTextures, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sourceFrame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceFrame.GET
  def _getM_sourceFrame(self) -> QVideoFrame:
    """
    Reads Qt's data member 'QVideoFrame QVideoFrameTextures::m_sourceFrame'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QVideoFrameTextures. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVideoFrame QVideoFrameTextures::m_sourceFrame
    address = self.uglySide.call(
        'ritual_get_19QVideoFrameTextures13m_sourceFrame',
    )
    from . import QVideoFrame
    return QVideoFrame._cuteInside(address, self)

  @overload(int)
  @abstract
  def texture(self, plane: int) -> Optional[QRhiTexture]:
    """
    Qt's 'QRhiTexture *QVideoFrameTextures::texture(uint plane) const', an
    abstract method: a class built on QVideoFrameTextures writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframetextures.html#texture

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceFrame.SET
  def _setM_sourceFrame(self, value: QVideoFrame) -> None:
    """
    Writes Qt's data member 'QVideoFrame QVideoFrameTextures::m_sourceFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoFrame
    if not isinstance(value, QVideoFrame):
      raise TypeException('m_sourceFrame', value, QVideoFrame)
    #  writes the data member QVideoFrame QVideoFrameTextures::m_sourceFrame
    self.uglySide.call(
        'ritual_set_19QVideoFrameTextures13m_sourceFrame',
        self._valueOf(value),
    )

  @overload(QVideoFrame)
  def setSourceFrame(self, sourceFrame: QVideoFrame) -> None:
    """
    Calls Qt's 'void QVideoFrameTextures::setSourceFrame(QVideoFrame
    sourceFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextures.html#setSourceFrame

    Parameters
    ----------

    sourceFrame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  void QVideoFrameTextures::setSourceFrame(QVideoFrame sourceFrame)
    self.uglySide.call(
        'ritual_ZN19QVideoFrameTextures14setSourceFrameE11QVideoFrame',
        self._valueOf(sourceFrame),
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
    'QVideoFrameTextures::QVideoFrameTextures()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextures.html#QVideoFrameTextures
    """
    #  QVideoFrameTextures::QVideoFrameTextures()
    self._noteCreation(QVideoFrameTextures, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QVideoFrameTexturesC1Ev',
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

  def onFrameEndInvoked(self) -> None:
    """
    Calls Qt's 'void QVideoFrameTextures::onFrameEndInvoked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextures.html#onFrameEndInvoked
    """
    #  void QVideoFrameTextures::onFrameEndInvoked()
    ritual = 'ritual_ZN19QVideoFrameTextures17onFrameEndInvokedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QVideoFrameTextures17onFrameEndInvokedEv'
    self.uglySide.call(ritual)

  def takeHandles(self) -> Optional[QVideoFrameTexturesHandles]:
    """
    Calls Qt's 'QVideoFrameTexturesHandlesUPtr
    QVideoFrameTextures::takeHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframetextures.html#takeHandles

    Returns
    -------

    Optional[QVideoFrameTexturesHandles]
      The object Qt gave out of its
      std::unique_ptr<QVideoFrameTexturesHandles>, which Python owns from
      here on; None when there was none.
    """
    #  QVideoFrameTexturesHandlesUPtr QVideoFrameTextures::takeHandles()
    address = self.uglySide.call(
        'ritual_ZN19QVideoFrameTextures11takeHandlesEv',
    )
    from . import QVideoFrameTexturesHandles
    return QVideoFrameTexturesHandles._cuteTaken(address)
