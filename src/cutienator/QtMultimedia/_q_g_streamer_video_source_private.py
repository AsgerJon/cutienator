"""
QGStreamerVideoSourcePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qgstreamervideosource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGStreamerVideoSourcePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QGStreamerVideoSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGStreamerVideoSource = WAIT['QGStreamerVideoSource']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGStreamerVideoSourcePrivate(QObjectPrivate):
  """
  The cute side of Qt's QGStreamerVideoSourcePrivate: a plain Python object
  standing in front of one C++ QGStreamerVideoSourcePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QGStreamerVideoSourcePrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGStreamerVideoSourcePrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'get'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGStreamerVideoSourcePrivate that Python can read are attributes, 3 in all:
  'gstBinDescription', 'platformCamera', 'captureSession'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGStreamerVideoSource *QGStreamerVideoSourcePrivate::q_func()
    const': takes in Python what 'QGStreamerVideoSource
    *QGStreamerVideoSourcePrivate::q_func()' takes.
  - Qt's 'void
    QGStreamerVideoSourcePrivate::createPlatformCamera(QGStreamerVideoSource
    *source, GstElementOrDescription elementOrDesc, bool active)': takes a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member QPlatformCamera *
    QGStreamerVideoSourcePrivate::platformCamera': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGStreamerVideoSourcePrivate is created at the first use, not by
    'QGStreamerVideoSourcePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGStreamerVideoSourcePrivate.
  - Each name of Qt's QGStreamerVideoSourcePrivate that has no cute function
    yet, 'createPlatformCamera', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGStreamerVideoSource)
  @overload(NoneType)
  def get(
      source: Optional[QGStreamerVideoSource],
  ) -> Optional[QGStreamerVideoSourcePrivate]:
    """
    Calls Qt's 'QGStreamerVideoSourcePrivate
    *QGStreamerVideoSourcePrivate::get(QGStreamerVideoSource *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamervideosourceprivate.html#get

    Parameters
    ----------

    source : Optional[QGStreamerVideoSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGStreamerVideoSourcePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGStreamerVideoSourcePrivate
    #      *QGStreamerVideoSourcePrivate::get(QGStreamerVideoSource *source)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN28QGStreamerVideoSourcePrivate3getEP21QGStreamerVideoSour'
        'ce',
        CuteMixin._addressOf(source),
    )
    return QGStreamerVideoSourcePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGStreamerVideoSourcePrivate'

  #  A C++ QGStreamerVideoSourcePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGStreamerVideoSourcePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGStreamerVideoSourcePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  gstBinDescription = Field()
  platformCamera = Field()
  captureSession = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gstBinDescription.GET
  def _getGstBinDescription(self) -> str:
    """
    Reads Qt's data member 'QString
    QGStreamerVideoSourcePrivate::gstBinDescription'.
    """
    #  reads the data member QString
    #      QGStreamerVideoSourcePrivate::gstBinDescription
    return self.uglySide.call(
        'ritual_get_28QGStreamerVideoSourcePrivate17gstBinDescription',
    )

  @platformCamera.GET
  def _getPlatformCamera(self) -> Optional[int]:
    """
    Reads Qt's data member 'QPlatformCamera *
    QGStreamerVideoSourcePrivate::platformCamera'.
    """
    #  reads the data member QPlatformCamera *
    #      QGStreamerVideoSourcePrivate::platformCamera
    return self.uglySide.call(
        'ritual_get_28QGStreamerVideoSourcePrivate14platformCamera',
    )

  @captureSession.GET
  def _getCaptureSession(self) -> Optional[QMediaCaptureSession]:
    """
    Reads Qt's data member 'QMediaCaptureSession *
    QGStreamerVideoSourcePrivate::captureSession'.
    """
    #  reads the data member QMediaCaptureSession *
    #      QGStreamerVideoSourcePrivate::captureSession
    address = self.uglySide.call(
        'ritual_get_28QGStreamerVideoSourcePrivate14captureSession',
    )
    from . import QMediaCaptureSession
    return QMediaCaptureSession._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gstBinDescription.SET
  def _setGstBinDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGStreamerVideoSourcePrivate::gstBinDescription'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('gstBinDescription', value, str)
    #  writes the data member QString
    #      QGStreamerVideoSourcePrivate::gstBinDescription
    self.uglySide.call(
        'ritual_set_28QGStreamerVideoSourcePrivate17gstBinDescription',
        value,
    )

  @captureSession.SET
  def _setCaptureSession(self, value: QMediaCaptureSession) -> None:
    """
    Writes Qt's data member 'QMediaCaptureSession *
    QGStreamerVideoSourcePrivate::captureSession'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMediaCaptureSession
    if not isinstance(value, (QMediaCaptureSession, NoneType)):
      raise TypeException(
          'captureSession', value, QMediaCaptureSession, NoneType)
    #  writes the data member QMediaCaptureSession *
    #      QGStreamerVideoSourcePrivate::captureSession
    self.uglySide.call(
        'ritual_set_28QGStreamerVideoSourcePrivate14captureSession',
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGStreamerVideoSourcePrivate::QGStreamerVideoSourcePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamervideosourceprivate.html
    """
    #  QGStreamerVideoSourcePrivate::QGStreamerVideoSourcePrivate()
    self._noteCreation(
        QGStreamerVideoSourcePrivate, lambda: Rituals.callFrom(
            'QtMultimedia', 'ritual_ZN28QGStreamerVideoSourcePrivateC1Ev',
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

  def q_func(self) -> Optional[QGStreamerVideoSource]:
    """
    Calls Qt's 'QGStreamerVideoSource
    *QGStreamerVideoSourcePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamervideosourceprivate.html#q_func

    Returns
    -------

    Optional[QGStreamerVideoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGStreamerVideoSource *QGStreamerVideoSourcePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QGStreamerVideoSourcePrivate6q_funcEv',
    )
    from . import QGStreamerVideoSource
    return QGStreamerVideoSource._cuteAt(address)

  @staticmethod
  def createPlatformCamera(*__, **_) -> Never:
    """
    Qt's 'void
    QGStreamerVideoSourcePrivate::createPlatformCamera(QGStreamerVideoSource
    *source, GstElementOrDescription elementOrDesc, bool active)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGStreamerVideoSourcePrivate.createPlatformCamera' has no cute "
        "function yet. Qt's 'void "
        "QGStreamerVideoSourcePrivate::createPlatformCamera(QGStreamerVideoS"
        "ource *source, GstElementOrDescription elementOrDesc, bool "
        "active)': takes a type Python has no way to hand over yet.")
