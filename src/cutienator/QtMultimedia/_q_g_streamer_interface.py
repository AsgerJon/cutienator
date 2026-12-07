"""
QGStreamerInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/spi/qgstreamerinterface.h, Qt 6.12.0.
#  Changes made here are lost, save 'gstPipeline', written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QObject
  from . import QAudioDevice, QCamera, QMediaCaptureSession, QMediaPlayer
  from . import QVideoFrame
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMediaCaptureSession = WAIT['QMediaCaptureSession']
  QMediaPlayer = WAIT['QMediaPlayer']
  QObject = WAIT['QObject']
  QVideoFrame = WAIT['QVideoFrame']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGStreamerInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGStreamerInterface: a plain Python object standing
  in front of one C++ QGStreamerInterface.

  What exists
  -----------

  Every function of Qt's QGStreamerInterface that has a ritual and that
  Python can call so far, 6 names in all: 'instance',
  'makeCustomGStreamerCamera', 'makeCustomGStreamerAudioInput',
  'makeCustomGStreamerAudioOutput', 'gstPipeline', 'gstBuffer'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGStreamerInterface::~QGStreamerInterface()': the destructor:
    Python never removes a C++ QGStreamerInterface.
  - Qt's 'QVideoFrame QGStreamerInterface::createFrameFromGstBuffer(GstBuffer
    *buffer, const GstVideoInfo &videoInfo)': names 'GstVideoInfo', which has
    no cute class yet.
  - Qt's 'QVideoFrame QGStreamerInterface::createFrameFromGstBuffer(GstBuffer
    *buffer, const GstVideoInfoDmaDrm &videoInfo)': names
    'GstVideoInfoDmaDrm', which has no cute class yet.

  What to expect
  --------------

  - The C++ QGStreamerInterface is created at the first use, not by
    'QGStreamerInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGStreamerInterface.
  - Each name of Qt's QGStreamerInterface that has no cute function yet,
    'createFrameFromGstBuffer', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - A class of a program built on QGStreamerInterface writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QGStreamerInterface]:
    """
    Calls Qt's 'QGStreamerInterface *QGStreamerInterface::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qgstreamerinterface.html#instance

    Returns
    -------

    Optional[QGStreamerInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGStreamerInterface *QGStreamerInterface::instance()
    address = Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QGStreamerInterface8instanceEv',
    )
    return QGStreamerInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGStreamerInterface'

  #  A C++ QGStreamerInterface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGStreamerInterface'

  #  The functions Qt calls itself that QGStreamerInterface is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'createFrameFromGstBuffer': (
          'QVideoFrame '
          'QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *, '
          'const GstVideoInfo &)',
          'QVideoFrame '
          'QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *, '
          'const GstVideoInfoDmaDrm &)',
      ),
  }

  #  The functions Qt calls itself that QGStreamerInterface is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'makeCustomGStreamerCamera': (
          ('_ZN19QGStreamerInterface25makeCustomGStreamerCameraERK10QByteAr'
           'rayP7QObject',
           ('address', 'address', 'QtMultimedia:QCamera'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtCore:QObject'),
           )),
          ('_ZN19QGStreamerInterface25makeCustomGStreamerCameraEP11_GstElem'
           'entP7QObject',
           ('address', 'address', 'QtMultimedia:QCamera'),
           (
               ('address', 'memory', ''),
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'makeCustomGStreamerAudioInput': (
          ('_ZN19QGStreamerInterface29makeCustomGStreamerAudioInputERK10QBy'
           'teArray',
           ('address', 'value', 'QtMultimedia:QAudioDevice'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'makeCustomGStreamerAudioOutput': (
          ('_ZN19QGStreamerInterface30makeCustomGStreamerAudioOutputERK10QB'
           'yteArray',
           ('address', 'value', 'QtMultimedia:QAudioDevice'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'gstPipeline': (
          ('_ZN19QGStreamerInterface11gstPipelineEP12QMediaPlayer',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtMultimedia:QMediaPlayer'),
           )),
          ('_ZN19QGStreamerInterface11gstPipelineEP20QMediaCaptureSession',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtMultimedia:QMediaCaptureSession'),
           )),
      ),
      'gstBuffer': (
          ('_ZN19QGStreamerInterface9gstBufferERK11QVideoFrame',
           ('address', 'memory', ''),
           (
               ('address', 'value', 'QtMultimedia:QVideoFrame'),
           )),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGStreamerInterface::QGStreamerInterface()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html#QGStreamerInterface
    """
    #  QGStreamerInterface::QGStreamerInterface()
    self._noteCreation(QGStreamerInterface, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QGStreamerInterfaceC1Ev',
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

  @overload(QByteArray, QObject)
  @overload(QByteArray, NoneType)
  @abstract
  def makeCustomGStreamerCamera(
      self,
      gstBinDescription: QByteArray,
      parent: Optional[QObject],
  ) -> Optional[QCamera]:
    """
    Qt's 'QCamera *QGStreamerInterface::makeCustomGStreamerCamera(const
    QByteArray &gstBinDescription, QObject *parent)', an abstract method: a
    class built on QGStreamerInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html#makeCustomGStreamerCamera

    Parameters
    ----------

    gstBinDescription : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(int, object)
  @overload(NoneType, object)
  @abstract
  def makeCustomGStreamerCamera(
      self,
      element: Optional[int],
      parent: Optional[QObject],
  ) -> Optional[QCamera]:
    """
    Qt's 'QCamera *QGStreamerInterface::makeCustomGStreamerCamera(GstElement
    *element, QObject *parent)', an abstract method: a class built on
    QGStreamerInterface writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html#makeCustomGStreamerCamera

    Parameters
    ----------

    element : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QByteArray)
  @abstract
  def makeCustomGStreamerAudioInput(
      self,
      gstreamerPipeline: QByteArray,
  ) -> QAudioDevice:
    """
    Qt's 'QAudioDevice
    QGStreamerInterface::makeCustomGStreamerAudioInput(const QByteArray
    &gstreamerPipeline)', an abstract method: a class built on
    QGStreamerInterface writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html

    Parameters
    ----------

    gstreamerPipeline : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """

  @overload(QByteArray)
  @abstract
  def makeCustomGStreamerAudioOutput(
      self,
      gstreamerPipeline: QByteArray,
  ) -> QAudioDevice:
    """
    Qt's 'QAudioDevice
    QGStreamerInterface::makeCustomGStreamerAudioOutput(const QByteArray
    &gstreamerPipeline)', an abstract method: a class built on
    QGStreamerInterface writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html

    Parameters
    ----------

    gstreamerPipeline : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QAudioDevice
      A new cute QAudioDevice around the copy Qt gave back. Python owns it.
    """

  @overload(object)
  @abstract
  def gstPipeline(self, a0: object) -> Optional[int]:
    """
    Qt's 'GstPipeline *QGStreamerInterface::gstPipeline(QMediaPlayer *a0)'
    and 'GstPipeline *QGStreamerInterface::gstPipeline(QMediaCaptureSession
    *a0)', two abstract methods declared here as one, by hand: a class
    built on QGStreamerInterface writes it, and Qt calls what it wrote, with
    either. Each takes a class that waits, which a signature of an abstract
    method writes 'object', so the two signatures of ClassGenerator are one,
    which worktoy refuses twice. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgstreamerinterface.html#gstPipeline

    Parameters
    ----------

    a0 : object
      The QMediaPlayer or the QMediaCaptureSession Qt hands, a cute object
      of its C++ object, or None where Qt hands no object.

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @overload(object)
  @abstract
  def gstBuffer(self, frame: QVideoFrame) -> Optional[int]:
    """
    Qt's 'GstBuffer *QGStreamerInterface::gstBuffer(const QVideoFrame
    &frame)', an abstract method: a class built on QGStreamerInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qgstreamerinterface.html#gstBuffer

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @staticmethod
  def createFrameFromGstBuffer(*__, **_) -> Never:
    """
    - Qt's 'QVideoFrame
      QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *buffer, const
      GstVideoInfo &videoInfo)': names 'GstVideoInfo', which has no cute
      class yet.
    - Qt's 'QVideoFrame
      QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *buffer, const
      GstVideoInfoDmaDrm &videoInfo)': names 'GstVideoInfoDmaDrm', which has
      no cute class yet.
    """
    raise NotImplementedError(
        "'QGStreamerInterface.createFrameFromGstBuffer' has no cute "
        "function yet. Qt's 'QVideoFrame "
        "QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *buffer, "
        "const GstVideoInfo &videoInfo)': names 'GstVideoInfo', which has "
        "no cute class yet. Qt's 'QVideoFrame "
        "QGStreamerInterface::createFrameFromGstBuffer(GstBuffer *buffer, "
        "const GstVideoInfoDmaDrm &videoInfo)': names 'GstVideoInfoDmaDrm', "
        "which has no cute class yet.")
