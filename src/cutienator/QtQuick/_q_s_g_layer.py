"""
QSGLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGLayer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QSGDynamicTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF, QSize
  from ..QtGui import QImage
  from . import QSGNode, QSGTexturePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QSGTexturePrivate = WAIT['QSGTexturePrivate']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGLayer(QSGDynamicTexture):
  """
  The cute side of Qt's QSGLayer: a plain Python object standing in front of
  one C++ QSGLayer.

  It is built on the cute 'QSGDynamicTexture', as Qt's QSGLayer is built on
  Qt's QSGDynamicTexture, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGLayer that has a ritual and that Python can call
  so far, 19 names in all: 'metaObject', 'tr', 'setItem', 'setRect',
  'setSize', 'scheduleUpdate', 'toImage', 'setLive', 'setRecursive',
  'setFormat', 'setHasMipmaps', 'setDevicePixelRatio', 'setMirrorHorizontal',
  'setMirrorVertical', 'setSamples', 'markDirtyTexture', 'invalidated',
  'updateRequested', 'scheduledUpdateCompleted'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGLayer::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QSGLayer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSGLayer::~QSGLayer()': the destructor: Python never removes a C++
    QSGLayer.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGLayer is created at the first use, not by 'QSGLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGLayer.
  - Qt tells when it has removed the C++ QSGLayer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QSGLayer, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Format(CuteNum):
    """The enum 'QSGLayer::Format' of Qt, with the 3 names Qt gives in it."""

    RGBA8 = Kee[int](1)
    RGBA16F = Kee[int](2)
    RGBA32F = Kee[int](3)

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
    Calls Qt's 'QString QSGLayer::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#tr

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
    #  QString QSGLayer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN8QSGLayer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGLayer'
  #  The signals Qt declares in QSGLayer, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('updateRequested', 'scheduledUpdateCompleted')

  #  What C++ makes a QSGLayer of, unasked, where a QSGLayer is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QSGLayer is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSGTexturePrivate',)

  #  A C++ QSGLayer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGLayer'

  #  The functions Qt calls itself that QSGLayer is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setItem': (
          ('_ZN8QSGLayer7setItemEP7QSGNode',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGNode'),
           )),
      ),
      'setRect': (
          ('_ZN8QSGLayer7setRectERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'setSize': (
          ('_ZN8QSGLayer7setSizeERK5QSize',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'scheduleUpdate': (
          ('_ZN8QSGLayer14scheduleUpdateEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'toImage': (
          ('_ZNK8QSGLayer7toImageEv',
           ('address', 'value', 'QtGui:QImage'),
           ()),
      ),
      'setLive': (
          ('_ZN8QSGLayer7setLiveEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setRecursive': (
          ('_ZN8QSGLayer12setRecursiveEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setFormat': (
          ('_ZN8QSGLayer9setFormatENS_6FormatE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQuick:QSGLayer.Format'),
           )),
      ),
      'setHasMipmaps': (
          ('_ZN8QSGLayer13setHasMipmapsEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setDevicePixelRatio': (
          ('_ZN8QSGLayer19setDevicePixelRatioEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'setMirrorHorizontal': (
          ('_ZN8QSGLayer19setMirrorHorizontalEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setMirrorVertical': (
          ('_ZN8QSGLayer17setMirrorVerticalEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setSamples': (
          ('_ZN8QSGLayer10setSamplesEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'markDirtyTexture': (
          ('_ZN8QSGLayer16markDirtyTextureEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'invalidated': (
          ('_ZN8QSGLayer11invalidatedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGLayer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGLayer::metaObject() const
    address = self.uglySide.call('ritual_ZNK8QSGLayer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def toImage(self) -> QImage:
    """
    Qt's 'QImage QSGLayer::toImage() const', an abstract method: a class
    built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGNode)
  @overload(NoneType)
  @abstract
  def setItem(self, item: Optional[QSGNode]) -> None:
    """
    Qt's 'void QSGLayer::setItem(QSGNode *item)', an abstract method: a class
    built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setItem

    Parameters
    ----------

    item : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QRectF)
  @abstract
  def setRect(self, logicalRect: QRectF) -> None:
    """
    Qt's 'void QSGLayer::setRect(const QRectF &logicalRect)', an abstract
    method: a class built on QSGLayer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setRect

    Parameters
    ----------

    logicalRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """

  @overload(QSize)
  @abstract
  def setSize(self, pixelSize: QSize) -> None:
    """
    Qt's 'void QSGLayer::setSize(const QSize &pixelSize)', an abstract
    method: a class built on QSGLayer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setSize

    Parameters
    ----------

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """

  @overload(bool)
  @abstract
  def setLive(self, live: bool) -> None:
    """
    Qt's 'void QSGLayer::setLive(bool live)', an abstract method: a class
    built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setLive

    Parameters
    ----------

    live : bool
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setRecursive(self, recursive: bool) -> None:
    """
    Qt's 'void QSGLayer::setRecursive(bool recursive)', an abstract method: a
    class built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setRecursive

    Parameters
    ----------

    recursive : bool
      Passed on as it is.
    """

  @overload(Format)
  @abstract
  def setFormat(self, format: Format) -> None:
    """
    Qt's 'void QSGLayer::setFormat(Format format)', an abstract method: a
    class built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setFormat

    Parameters
    ----------

    format : Format
      Passed on as its number.
    """

  @overload(bool)
  @abstract
  def setHasMipmaps(self, mipmap: bool) -> None:
    """
    Qt's 'void QSGLayer::setHasMipmaps(bool mipmap)', an abstract method: a
    class built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setHasMipmaps

    Parameters
    ----------

    mipmap : bool
      Passed on as it is.
    """

  @overload(float)
  @abstract
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Qt's 'void QSGLayer::setDevicePixelRatio(qreal ratio)', an abstract
    method: a class built on QSGLayer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setMirrorHorizontal(self, mirror: bool) -> None:
    """
    Qt's 'void QSGLayer::setMirrorHorizontal(bool mirror)', an abstract
    method: a class built on QSGLayer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setMirrorHorizontal

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """

  @overload(bool)
  @abstract
  def setMirrorVertical(self, mirror: bool) -> None:
    """
    Qt's 'void QSGLayer::setMirrorVertical(bool mirror)', an abstract method:
    a class built on QSGLayer writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setMirrorVertical

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def setSamples(self, samples: int) -> None:
    """
    Qt's 'void QSGLayer::setSamples(int samples)', an abstract method: a
    class built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#setSamples

    Parameters
    ----------

    samples : int
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGTexturePrivate)
  def __init__(self, dd: QSGTexturePrivate) -> None:
    """
    Notes what was given, for Qt's 'QSGLayer::QSGLayer(QSGTexturePrivate
    &dd)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#QSGLayer

    Parameters
    ----------

    dd : QSGTexturePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSGLayer::QSGLayer(QSGTexturePrivate &dd)
    self._noteCreation(QSGLayer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN8QSGLayerC1ER17QSGTexturePrivate',
        self._addressOf(dd),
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
  def scheduleUpdate(self) -> None:
    """
    Qt's 'void QSGLayer::scheduleUpdate()', an abstract method: a class built
    on QSGLayer writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#scheduleUpdate
    """

  @abstract
  def markDirtyTexture(self) -> None:
    """
    Qt's 'void QSGLayer::markDirtyTexture()', an abstract method: a class
    built on QSGLayer writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#markDirtyTexture
    """

  @abstract
  def invalidated(self) -> None:
    """
    Qt's 'void QSGLayer::invalidated()', an abstract method: a class built on
    QSGLayer writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#invalidated
    """

  def updateRequested(self) -> None:
    """
    Calls Qt's 'void QSGLayer::updateRequested()'.

    Qt's own words: https://doc.qt.io/qt-6/qsglayer.html#updateRequested
    """
    #  void QSGLayer::updateRequested()
    self.uglySide.call('ritual_ZN8QSGLayer15updateRequestedEv')

  def scheduledUpdateCompleted(self) -> None:
    """
    Calls Qt's 'void QSGLayer::scheduledUpdateCompleted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsglayer.html#scheduledUpdateCompleted
    """
    #  void QSGLayer::scheduledUpdateCompleted()
    self.uglySide.call('ritual_ZN8QSGLayer24scheduledUpdateCompletedEv')


#  Qt's 'QHash<QQuickItem *, QSGLayer *>', which 'QHash[QQuickItem,
#  QSGLayer]' gives. It is completed here, in the file of the class whose
#  rituals it has.
from . import QQuickItem
QHash.createSpecialization(
    QQuickItem, QSGLayer, 'address',
    keyCrossing='address',
    make='ritual_map_make_QHash_QQuickItem_ptr_QSGLayer_ptr',
    put='ritual_map_put_QHash_QQuickItem_ptr_QSGLayer_ptr',
    size='ritual_map_size_QHash_QQuickItem_ptr_QSGLayer_ptr',
    key='ritual_map_key_QHash_QQuickItem_ptr_QSGLayer_ptr',
    value='ritual_map_value_QHash_QQuickItem_ptr_QSGLayer_ptr',
    has='ritual_map_has_QHash_QQuickItem_ptr_QSGLayer_ptr',
    get='ritual_map_get_QHash_QQuickItem_ptr_QSGLayer_ptr',
    drop='ritual_map_drop_QHash_QQuickItem_ptr_QSGLayer_ptr',
)
