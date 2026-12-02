"""
QGraphicsFrameCapturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgraphicsframecapture_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsFrameCapturePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhi
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsFrameCapturePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsFrameCapturePrivate: a plain Python object
  standing in front of one C++ QGraphicsFrameCapturePrivate.

  What exists
  -----------

  Every function of Qt's QGraphicsFrameCapturePrivate that has a ritual and
  that Python can call so far, 12 names in all: 'setRhi',
  'startCaptureFrame', 'endCaptureFrame', 'capturePath', 'setCapturePath',
  'capturePrefix', 'setCapturePrefix', 'capturedFileName',
  'capturedFilesNames', 'initialized', 'isCapturing', 'openCapture'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsFrameCapturePrivate that Python can read are attributes, 6 in all:
  'm_rhi', 'm_rhiHandles', 'm_nativeHandle', 'm_capturePath',
  'm_capturePrefix', 'm_capturedFilesNames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsFrameCapturePrivate::~QGraphicsFrameCapturePrivate()': the
    destructor: Python never removes a C++ QGraphicsFrameCapturePrivate.
  - Qt's 'writes the data member void *
    QGraphicsFrameCapturePrivate::m_nativeHandle': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGraphicsFrameCapturePrivate is created at the first use, not by
    'QGraphicsFrameCapturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsFrameCapturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsFrameCapturePrivate'

  #  A C++ QGraphicsFrameCapturePrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsFrameCapturePrivate'

  #  The functions Qt calls itself that QGraphicsFrameCapturePrivate is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'capturedFilesNames': (
          'QStringList QGraphicsFrameCapturePrivate::capturedFilesNames() '
          'const',
      ),
  }

  #  The functions Qt calls itself that QGraphicsFrameCapturePrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setRhi': (
          ('_ZN28QGraphicsFrameCapturePrivate6setRhiEP4QRhi',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QRhi'),
           )),
      ),
      'startCaptureFrame': (
          ('_ZN28QGraphicsFrameCapturePrivate17startCaptureFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'endCaptureFrame': (
          ('_ZN28QGraphicsFrameCapturePrivate15endCaptureFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setCapturePath': (
          ('_ZN28QGraphicsFrameCapturePrivate14setCapturePathERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setCapturePrefix': (
          ('_ZN28QGraphicsFrameCapturePrivate16setCapturePrefixERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'capturedFileName': (
          ('_ZNK28QGraphicsFrameCapturePrivate16capturedFileNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'initialized': (
          ('_ZNK28QGraphicsFrameCapturePrivate11initializedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isCapturing': (
          ('_ZNK28QGraphicsFrameCapturePrivate11isCapturingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'openCapture': (
          ('_ZN28QGraphicsFrameCapturePrivate11openCaptureEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsFrameCapturePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rhi = Field()
  m_rhiHandles = Field()
  m_nativeHandle = Field()
  m_capturePath = Field()
  m_capturePrefix = Field()
  m_capturedFilesNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QGraphicsFrameCapturePrivate::m_rhi'.
    """
    #  reads the data member QRhi * QGraphicsFrameCapturePrivate::m_rhi
    address = self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate5m_rhi',
    )
    from . import QRhi
    return QRhi._cuteAt(address)

  @m_rhiHandles.GET
  def _getM_rhiHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Reads Qt's data member 'QRhiNativeHandles *
    QGraphicsFrameCapturePrivate::m_rhiHandles'.
    """
    #  reads the data member QRhiNativeHandles *
    #      QGraphicsFrameCapturePrivate::m_rhiHandles
    address = self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate12m_rhiHandles',
    )
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  @m_nativeHandle.GET
  def _getM_nativeHandle(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QGraphicsFrameCapturePrivate::m_nativeHandle'.
    """
    #  reads the data member void *
    #      QGraphicsFrameCapturePrivate::m_nativeHandle
    return self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate14m_nativeHandle',
    )

  @m_capturePath.GET
  def _getM_capturePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QGraphicsFrameCapturePrivate::m_capturePath'.
    """
    #  reads the data member QString
    #      QGraphicsFrameCapturePrivate::m_capturePath
    return self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate13m_capturePath',
    )

  @m_capturePrefix.GET
  def _getM_capturePrefix(self) -> str:
    """
    Reads Qt's data member 'QString
    QGraphicsFrameCapturePrivate::m_capturePrefix'.
    """
    #  reads the data member QString
    #      QGraphicsFrameCapturePrivate::m_capturePrefix
    return self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate15m_capturePrefix',
    )

  @m_capturedFilesNames.GET
  def _getM_capturedFilesNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QGraphicsFrameCapturePrivate::m_capturedFilesNames' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphicsFrameCapturePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QGraphicsFrameCapturePrivate::m_capturedFilesNames
    address = self.uglySide.call(
        'ritual_get_28QGraphicsFrameCapturePrivate20m_capturedFilesNames',
    )
    return QStringList._cuteInside(address, self)

  def capturePath(self) -> str:
    """
    Calls Qt's 'QString QGraphicsFrameCapturePrivate::capturePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#capturePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGraphicsFrameCapturePrivate::capturePath() const
    return self.uglySide.call(
        'ritual_ZNK28QGraphicsFrameCapturePrivate11capturePathEv',
    )

  def capturePrefix(self) -> str:
    """
    Calls Qt's 'QString QGraphicsFrameCapturePrivate::capturePrefix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#capturePrefix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGraphicsFrameCapturePrivate::capturePrefix() const
    return self.uglySide.call(
        'ritual_ZNK28QGraphicsFrameCapturePrivate13capturePrefixEv',
    )

  def capturedFileName(self) -> str:
    """
    Calls Qt's 'QString QGraphicsFrameCapturePrivate::capturedFileName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#capturedFileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGraphicsFrameCapturePrivate::capturedFileName() const
    ritual = 'ritual_ZNK28QGraphicsFrameCapturePrivate16capturedFileNameEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QGraphicsFrameCapturePrivate16capturedFileNameEv')
    return self.uglySide.call(ritual)

  def capturedFilesNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList
    QGraphicsFrameCapturePrivate::capturedFilesNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QGraphicsFrameCapturePrivate::capturedFilesNames() const
    address = self.uglySide.call(
        'ritual_ZNK28QGraphicsFrameCapturePrivate18capturedFilesNamesEv',
    )
    return QStringList._cuteOwning(address)

  @abstract
  def initialized(self) -> bool:
    """
    Qt's 'bool QGraphicsFrameCapturePrivate::initialized() const', an
    abstract method: a class built on QGraphicsFrameCapturePrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#initialized
    """

  @abstract
  def isCapturing(self) -> bool:
    """
    Qt's 'bool QGraphicsFrameCapturePrivate::isCapturing() const', an
    abstract method: a class built on QGraphicsFrameCapturePrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#isCapturing
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QGraphicsFrameCapturePrivate::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QGraphicsFrameCapturePrivate::m_rhi
    self.uglySide.call(
        'ritual_set_28QGraphicsFrameCapturePrivate5m_rhi',
        self._addressOf(value),
    )

  @m_rhiHandles.SET
  def _setM_rhiHandles(self, value: QRhiNativeHandles) -> None:
    """
    Writes Qt's data member 'QRhiNativeHandles *
    QGraphicsFrameCapturePrivate::m_rhiHandles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiNativeHandles
    if not isinstance(value, (QRhiNativeHandles, NoneType)):
      raise TypeException('m_rhiHandles', value, QRhiNativeHandles, NoneType)
    #  writes the data member QRhiNativeHandles *
    #      QGraphicsFrameCapturePrivate::m_rhiHandles
    self.uglySide.call(
        'ritual_set_28QGraphicsFrameCapturePrivate12m_rhiHandles',
        self._addressOf(value),
    )

  @m_capturePath.SET
  def _setM_capturePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGraphicsFrameCapturePrivate::m_capturePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_capturePath', value, str)
    #  writes the data member QString
    #      QGraphicsFrameCapturePrivate::m_capturePath
    self.uglySide.call(
        'ritual_set_28QGraphicsFrameCapturePrivate13m_capturePath', value,
    )

  @m_capturePrefix.SET
  def _setM_capturePrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGraphicsFrameCapturePrivate::m_capturePrefix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_capturePrefix', value, str)
    #  writes the data member QString
    #      QGraphicsFrameCapturePrivate::m_capturePrefix
    self.uglySide.call(
        'ritual_set_28QGraphicsFrameCapturePrivate15m_capturePrefix', value,
    )

  @m_capturedFilesNames.SET
  def _setM_capturedFilesNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QGraphicsFrameCapturePrivate::m_capturedFilesNames'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_capturedFilesNames', value, QStringList)
    #  writes the data member QStringList
    #      QGraphicsFrameCapturePrivate::m_capturedFilesNames
    self.uglySide.call(
        'ritual_set_28QGraphicsFrameCapturePrivate20m_capturedFilesNames',
        self._valueOf(value),
    )

  @overload(QRhi)
  @overload(NoneType)
  @abstract
  def setRhi(self, rhi: Optional[QRhi]) -> None:
    """
    Qt's 'void QGraphicsFrameCapturePrivate::setRhi(QRhi *rhi)', an abstract
    method: a class built on QGraphicsFrameCapturePrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#setRhi

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(str)
  def setCapturePath(self, path: str) -> None:
    """
    Calls Qt's 'void QGraphicsFrameCapturePrivate::setCapturePath(const
    QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#setCapturePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGraphicsFrameCapturePrivate::setCapturePath(const QString &path)
    ritual = (
        'ritual_ZN28QGraphicsFrameCapturePrivate14setCapturePathERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QGraphicsFrameCapturePrivate14setCapturePathERK7Q'
          'String')
    self.uglySide.call(ritual, path)

  @overload(str)
  def setCapturePrefix(self, prefix: str) -> None:
    """
    Calls Qt's 'void QGraphicsFrameCapturePrivate::setCapturePrefix(const
    QString &prefix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#setCapturePrefix

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGraphicsFrameCapturePrivate::setCapturePrefix(const QString
    #      &prefix)
    ritual = (
        'ritual_ZN28QGraphicsFrameCapturePrivate16setCapturePrefixERK7QStri'
        'ng')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QGraphicsFrameCapturePrivate16setCapturePrefixERK'
          '7QString')
    self.uglySide.call(ritual, prefix)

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
    'QGraphicsFrameCapturePrivate::QGraphicsFrameCapturePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html
    """
    #  QGraphicsFrameCapturePrivate::QGraphicsFrameCapturePrivate()
    self._noteCreation(QGraphicsFrameCapturePrivate, lambda: Rituals.call(
        'ritual_ZN28QGraphicsFrameCapturePrivateC1Ev',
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

  @abstract
  def startCaptureFrame(self) -> None:
    """
    Qt's 'void QGraphicsFrameCapturePrivate::startCaptureFrame()', an
    abstract method: a class built on QGraphicsFrameCapturePrivate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html
    """

  @abstract
  def endCaptureFrame(self) -> None:
    """
    Qt's 'void QGraphicsFrameCapturePrivate::endCaptureFrame()', an abstract
    method: a class built on QGraphicsFrameCapturePrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#endCaptureFrame
    """

  @abstract
  def openCapture(self) -> None:
    """
    Qt's 'void QGraphicsFrameCapturePrivate::openCapture()', an abstract
    method: a class built on QGraphicsFrameCapturePrivate writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsframecaptureprivate.html#openCapture
    """
