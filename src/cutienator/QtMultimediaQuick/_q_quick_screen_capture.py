"""
QQuickScreenCapture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qquickscreencapture_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickScreenCapture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtMultimedia import QScreenCapture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtQuick import QQuickScreenInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickScreenInfo = WAIT['QQuickScreenInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickScreenCapture(QScreenCapture):
  """
  The cute side of Qt's QQuickScreenCapture: a plain Python object standing
  in front of one C++ QQuickScreenCapture.

  It is built on the cute 'QScreenCapture', as Qt's QQuickScreenCapture is
  built on Qt's QScreenCapture, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickScreenCapture that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'qmlSetScreen',
  'ensureQmlScreen', 'qmlSetMaximumFrameRate', 'qmlMaximumFrameRate',
  'qmlResetMaximumFrameRate', 'screenChanged'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QQuickScreenCapture that
  Python can read are attributes, 1 in all: 'm_qmlScreen'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickScreenCapture::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickScreenCapture::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QQuickScreenInfo>
    QQuickScreenCapture::m_qmlScreen': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickScreenCapture is created at the first use, not by
    'QQuickScreenCapture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickScreenCapture.
  - Qt tells when it has removed the C++ QQuickScreenCapture. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickScreenCapture::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickscreencapture.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickScreenCapture::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimediaQuick', 'ritual_ZN19QQuickScreenCapture2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickScreenCapture'
  #  The signals Qt declares in QQuickScreenCapture, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('screenChanged',)

  #  What C++ makes a QQuickScreenCapture of, unasked, where a
  #  QQuickScreenCapture is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickScreenCapture is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickScreenCapture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_qmlScreen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_qmlScreen.GET
  def _getM_qmlScreen(self) -> Optional[QQuickScreenInfo]:
    """
    Reads Qt's data member 'QPointer<QQuickScreenInfo>
    QQuickScreenCapture::m_qmlScreen'.
    """
    #  reads the data member QPointer<QQuickScreenInfo>
    #      QQuickScreenCapture::m_qmlScreen
    address = self.uglySide.call(
        'ritual_get_19QQuickScreenCapture11m_qmlScreen',
    )
    from ..QtQuick import QQuickScreenInfo
    return QQuickScreenInfo._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickScreenCapture::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickScreenCapture::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickScreenCapture10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def qmlMaximumFrameRate(self) -> float:
    """
    Calls Qt's 'qreal QQuickScreenCapture::qmlMaximumFrameRate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#qmlMaximumFrameRate
    """
    #  qreal QQuickScreenCapture::qmlMaximumFrameRate() const
    return self.uglySide.call(
        'ritual_ZNK19QQuickScreenCapture19qmlMaximumFrameRateEv',
    )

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickScreenCapture::QQuickScreenCapture(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#QQuickScreenCapture

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickScreenCapture::QQuickScreenCapture(QObject *parent)
    self._noteCreation(QQuickScreenCapture, lambda: Rituals.callFrom(
        'QtMultimediaQuick', 'ritual_ZN19QQuickScreenCaptureC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QQuickScreenInfo)
  @overload(NoneType)
  def qmlSetScreen(self, newQmlScreen: Optional[QQuickScreenInfo]) -> None:
    """
    Calls Qt's 'void QQuickScreenCapture::qmlSetScreen(QQuickScreenInfo
    *newQmlScreen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#qmlSetScreen

    Parameters
    ----------

    newQmlScreen : Optional[QQuickScreenInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScreenCapture::qmlSetScreen(QQuickScreenInfo *newQmlScreen)
    self.uglySide.call(
        'ritual_ZN19QQuickScreenCapture12qmlSetScreenEP16QQuickScreenInfo',
        self._addressOf(newQmlScreen),
    )

  def ensureQmlScreen(self) -> Optional[QQuickScreenInfo]:
    """
    Calls Qt's 'QQuickScreenInfo *QQuickScreenCapture::ensureQmlScreen()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#ensureQmlScreen

    Returns
    -------

    Optional[QQuickScreenInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScreenInfo *QQuickScreenCapture::ensureQmlScreen()
    address = self.uglySide.call(
        'ritual_ZN19QQuickScreenCapture15ensureQmlScreenEv',
    )
    from ..QtQuick import QQuickScreenInfo
    return QQuickScreenInfo._cuteAt(address)

  @overload(float)
  def qmlSetMaximumFrameRate(self, frameRate: float) -> None:
    """
    Calls Qt's 'void QQuickScreenCapture::qmlSetMaximumFrameRate(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#qmlSetMaximumFrameRate

    Parameters
    ----------

    frameRate : float
      Passed on as it is.
    """
    #  void QQuickScreenCapture::qmlSetMaximumFrameRate(qreal a0)
    self.uglySide.call(
        'ritual_ZN19QQuickScreenCapture22qmlSetMaximumFrameRateEd',
        frameRate,
    )

  def qmlResetMaximumFrameRate(self) -> None:
    """
    Calls Qt's 'void QQuickScreenCapture::qmlResetMaximumFrameRate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#qmlResetMaximumFrameRate
    """
    #  void QQuickScreenCapture::qmlResetMaximumFrameRate()
    self.uglySide.call(
        'ritual_ZN19QQuickScreenCapture24qmlResetMaximumFrameRateEv',
    )

  @overload(QQuickScreenInfo)
  @overload(NoneType)
  def screenChanged(self, a0: Optional[QQuickScreenInfo]) -> None:
    """
    Calls Qt's 'void QQuickScreenCapture::screenChanged(QQuickScreenInfo
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscreencapture.html#screenChanged

    Parameters
    ----------

    a0 : Optional[QQuickScreenInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScreenCapture::screenChanged(QQuickScreenInfo *a0)
    self.uglySide.call(
        'ritual_ZN19QQuickScreenCapture13screenChangedEP16QQuickScreenInfo',
        self._addressOf(a0),
    )
