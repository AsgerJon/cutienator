"""
QCustom3DLabel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qcustom3dlabel.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', '_refuseNoOpenGL', '__opengl_there__', written by
#  hand on 2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QCustom3DItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QFont, QQuaternion, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QFont = WAIT['QFont']
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCustom3DLabel(QCustom3DItem):
  """
  The cute side of Qt's QCustom3DLabel: a plain Python object standing in
  front of one C++ QCustom3DLabel.

  It is built on the cute 'QCustom3DItem', as Qt's QCustom3DLabel is built on
  Qt's QCustom3DItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DLabel that has a ritual and that Python can
  call so far, 23 names in all: 'metaObject', 'tr', 'setText', 'text',
  'setFont', 'font', 'setTextColor', 'textColor', 'setBackgroundColor',
  'backgroundColor', 'setBorderEnabled', 'isBorderEnabled',
  'setBackgroundEnabled', 'isBackgroundEnabled', 'setFacingCamera',
  'isFacingCamera', 'textChanged', 'fontChanged', 'textColorChanged',
  'backgroundColorChanged', 'borderEnabledChanged',
  'backgroundEnabledChanged', 'facingCameraChanged'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCustom3DLabel::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QCustom3DLabel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QCustom3DLabel::~QCustom3DLabel()': the destructor: Python never
    removes a C++ QCustom3DLabel.

  What has no ritual
  ------------------

  6 of the 34 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QCustom3DLabel is created by 'QCustom3DLabel(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCustom3DLabel.
  - Qt tells when it has removed the C++ QCustom3DLabel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseNoOpenGL(function: str) -> None:
    """
    Refuses a call where no OpenGL can be used, for a function of Qt that
    asks OpenGL what it can do without a look, and ends the program where
    there is none, as on the platform 'offscreen'. Qt asks by a context
    that is current, or by one of its own, and once in a program: so this
    looks in the same way, and no more once OpenGL was there. Written by
    hand on 2026-12-22 (the ledger's P208).

    Parameters
    ----------

    function : str
      The function of Qt, for the words of the error.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, or its platform has no OpenGL.
    """
    from ..QtGui import QGuiApplication, QOffscreenSurface, QOpenGLContext
    QGuiApplication._refuseMissing(function)
    if QCustom3DLabel.__opengl_there__:
      return
    if QOpenGLContext.currentContext() is None:
      surface, context = QOffscreenSurface(), QOpenGLContext()
      surface.create()
      if not (context.create() and context.makeCurrent(surface)):
        infoSpec = """Qt's '%s' asks OpenGL what it can do, and the platform
        this program runs on, '%s', has no OpenGL."""
        info = infoSpec % (function, QGuiApplication.platformName())
        raise RuntimeError(' '.join(info.split()))
      context.doneCurrent()
    type.__setattr__(QCustom3DLabel, '__opengl_there__', True)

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
    Calls Qt's 'QString QCustom3DLabel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#tr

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
    #  QString QCustom3DLabel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN14QCustom3DLabel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustom3DLabel'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'
  #  The signals Qt declares in QCustom3DLabel, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'textChanged', 'fontChanged', 'textColorChanged',
      'backgroundColorChanged', 'borderEnabledChanged',
      'backgroundEnabledChanged', 'facingCameraChanged',
  )

  #  A C++ QCustom3DLabel Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCustom3DLabel'

  #  Fallback Variables

  #  Private Variables
  #  Whether OpenGL was there when a label was made; see '_refuseNoOpenGL'.
  __opengl_there__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCustom3DLabel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCustom3DLabel::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QCustom3DLabel10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def text(self) -> str:
    """
    Calls Qt's 'QString QCustom3DLabel::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCustom3DLabel::text() const
    return self.uglySide.call('ritual_ZNK14QCustom3DLabel4textEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QCustom3DLabel::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QCustom3DLabel::font() const
    address = self.uglySide.call('ritual_ZNK14QCustom3DLabel4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def textColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCustom3DLabel::textColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#textColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCustom3DLabel::textColor() const
    address = self.uglySide.call('ritual_ZNK14QCustom3DLabel9textColorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def backgroundColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCustom3DLabel::backgroundColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#backgroundColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCustom3DLabel::backgroundColor() const
    address = self.uglySide.call(
        'ritual_ZNK14QCustom3DLabel15backgroundColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def isBorderEnabled(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DLabel::isBorderEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#isBorderEnabled
    """
    #  bool QCustom3DLabel::isBorderEnabled() const
    return self.uglySide.call(
        'ritual_ZNK14QCustom3DLabel15isBorderEnabledEv',
    )

  def isBackgroundEnabled(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DLabel::isBackgroundEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#isBackgroundEnabled
    """
    #  bool QCustom3DLabel::isBackgroundEnabled() const
    return self.uglySide.call(
        'ritual_ZNK14QCustom3DLabel19isBackgroundEnabledEv',
    )

  def isFacingCamera(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DLabel::isFacingCamera() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#isFacingCamera
    """
    #  bool QCustom3DLabel::isFacingCamera() const
    return self.uglySide.call('ritual_ZNK14QCustom3DLabel14isFacingCameraEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCustom3DLabel::setText(const QString &text)
    self.uglySide.call('ritual_ZN14QCustom3DLabel7setTextERK7QString', text)

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#setFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QCustom3DLabel::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel7setFontERK5QFont', self._valueOf(font),
    )

  @overload(QColor)
  def setTextColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setTextColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#setTextColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DLabel::setTextColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel12setTextColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QColor)
  def setBackgroundColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setBackgroundColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#setBackgroundColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DLabel::setBackgroundColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel18setBackgroundColorERK6QColor',
        self._valueOf(color),
    )

  @overload(bool)
  def setBorderEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setBorderEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#setBorderEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::setBorderEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel16setBorderEnabledEb', enabled,
    )

  @overload(bool)
  def setBackgroundEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setBackgroundEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#setBackgroundEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::setBackgroundEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel20setBackgroundEnabledEb', enabled,
    )

  @overload(bool)
  def setFacingCamera(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::setFacingCamera(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#setFacingCamera

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::setFacingCamera(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel15setFacingCameraEb', enabled,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QCustom3DLabel::QCustom3DLabel(QObject *parent)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#QCustom3DLabel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, or its platform has no OpenGL, as
      'offscreen': Qt asks OpenGL how large an image it takes, and C++ ends
      the program there.
    """
    #  QCustom3DLabel::QCustom3DLabel(QObject *parent)
    self._refuseNoOpenGL('QCustom3DLabel::QCustom3DLabel')
    self._noteCreation(QCustom3DLabel, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN14QCustom3DLabelC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(str, QFont, QVector3D, QVector3D, QQuaternion)
  @overload(str, QFont, QVector3D, QVector3D, QQuaternion, QObject)
  @overload(str, QFont, QVector3D, QVector3D, QQuaternion, NoneType)
  def __init__(
      self,
      text: str,
      font: QFont,
      position: QVector3D,
      scaling: QVector3D,
      rotation: QQuaternion,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QCustom3DLabel::QCustom3DLabel(const QString &text, const
    QFont &font, const QVector3D &position, const QVector3D &scaling, const
    QQuaternion &rotation, QObject *parent)' at once: Qt watches the object
    from then on.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#QCustom3DLabel

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, or its platform has no OpenGL, as
      'offscreen': Qt asks OpenGL how large an image it takes, and C++ ends
      the program there.
    """
    #  QCustom3DLabel::QCustom3DLabel(const QString &text, const QFont &font,
    #      const QVector3D &position, const QVector3D &scaling, const
    #      QQuaternion &rotation, QObject *parent)
    self._refuseNoOpenGL('QCustom3DLabel::QCustom3DLabel')
    self._noteCreation(QCustom3DLabel, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN14QCustom3DLabelC1ERK7QStringRK5QFontRK9QVector3DS8_RK11Q'
        'QuaternionP7QObject',
        text, self._valueOf(font), self._valueOf(position),
        self._valueOf(scaling), self._valueOf(rotation),
        self._addressOf(parent),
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

  @overload(str)
  def textChanged(self, text: str) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::textChanged(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#textChanged

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCustom3DLabel::textChanged(const QString &text)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel11textChangedERK7QString', text,
    )

  @overload(QFont)
  def fontChanged(self, font: QFont) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::fontChanged(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabel.html#fontChanged

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QCustom3DLabel::fontChanged(const QFont &font)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel11fontChangedERK5QFont',
        self._valueOf(font),
    )

  @overload(QColor)
  def textColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::textColorChanged(const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#textColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DLabel::textColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel16textColorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(QColor)
  def backgroundColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::backgroundColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#backgroundColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DLabel::backgroundColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel22backgroundColorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(bool)
  def borderEnabledChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::borderEnabledChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#borderEnabledChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::borderEnabledChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel20borderEnabledChangedEb', enabled,
    )

  @overload(bool)
  def backgroundEnabledChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::backgroundEnabledChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#backgroundEnabledChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::backgroundEnabledChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel24backgroundEnabledChangedEb', enabled,
    )

  @overload(bool)
  def facingCameraChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DLabel::facingCameraChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabel.html#facingCameraChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DLabel::facingCameraChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN14QCustom3DLabel19facingCameraChangedEb', enabled,
    )
