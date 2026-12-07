"""
Qt3DExtras::QAbstractSpriteSheet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qabstractspritesheet.h, Qt 6.12.0. Changes made here are
#  lost, save 'textureTransform', 'textureTransformChanged', written by
#  hand on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSpriteSheet(Qt3DCore.QNode):
  """
  The cute side of Qt's Qt3DExtras::QAbstractSpriteSheet: a plain Python
  object standing in front of one C++ Qt3DExtras::QAbstractSpriteSheet.

  It is built on the cute 'Qt3DCore::QNode', as Qt's
  Qt3DExtras::QAbstractSpriteSheet is built on Qt's Qt3DCore::QNode, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QAbstractSpriteSheet that has a ritual
  and that Python can call so far, 11 names in all: 'metaObject', 'tr',
  'texture', 'currentIndex', 'setTexture', 'setCurrentIndex',
  'textureChanged', 'currentIndexChanged', 'd_func', 'textureTransform',
  'textureTransformChanged'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::QAbstractSpriteSheet::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int Qt3DExtras::QAbstractSpriteSheet::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DExtras::QAbstractSpriteSheet::~QAbstractSpriteSheet()': the
    destructor: Python never removes a C++ Qt3DExtras::QAbstractSpriteSheet.
  - Qt's 'const QAbstractSpriteSheetPrivate
    *Qt3DExtras::QAbstractSpriteSheet::d_func() const': takes in Python what
    'QAbstractSpriteSheetPrivate *Qt3DExtras::QAbstractSpriteSheet::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 18 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::QAbstractSpriteSheet is created at the first use, not
    by 'Qt3DExtras::QAbstractSpriteSheet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QAbstractSpriteSheet.
  - Qt tells when it has removed the C++ Qt3DExtras::QAbstractSpriteSheet.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Qt's 'textureTransform' and the signal 'textureTransformChanged' give
    a cute QMatrix3x3, a class written by hand for Qt's QGenericMatrix<3,
    3, float>; a function connected to the signal is handed a copy Python
    owns.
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
    Calls Qt's 'QString Qt3DExtras::QAbstractSpriteSheet::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#tr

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
    #  QString Qt3DExtras::QAbstractSpriteSheet::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QAbstractSpriteSheet'
  #  The signals Qt declares in Qt3DExtras::QAbstractSpriteSheet, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'textureChanged', 'textureTransformChanged', 'currentIndexChanged',
  )

  #  A C++ Qt3DExtras::QAbstractSpriteSheet Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QAbstractSpriteSheet'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DExtras::QAbstractSpriteSheet::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DExtras::QAbstractSpriteSheet::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def texture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Calls Qt's 'Qt3DRender::QAbstractTexture
    *Qt3DExtras::QAbstractSpriteSheet::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#texture

    Returns
    -------

    Optional[Qt3DRender.QAbstractTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QAbstractSpriteSheet::texture() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet7textureEv',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  def currentIndex(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QAbstractSpriteSheet::currentIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#currentIndex
    """
    #  int Qt3DExtras::QAbstractSpriteSheet::currentIndex() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet12currentIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DRender.QAbstractTexture'])
  @overload(NoneType)
  def setTexture(
      self,
      texture: Optional[Qt3DRender.QAbstractTexture],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractSpriteSheet::setTexture(Qt3DRender::QAbstractTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#setTexture

    Parameters
    ----------

    texture : Optional[Qt3DRender.QAbstractTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QAbstractSpriteSheet::setTexture(Qt3DRender::
    #      QAbstractTexture *texture)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet10setTextureEPN10Qt3DRe'
        'nder16QAbstractTextureE',
        self._addressOf(texture),
    )

  @overload(int)
  def setCurrentIndex(self, currentIndex: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QAbstractSpriteSheet::setCurrentIndex(int
    currentIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractSpriteSheet::setCurrentIndex(int
    #      currentIndex)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet15setCurrentIndexEi',
        currentIndex,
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

  @overload(WAIT['Qt3DExtras.QAbstractSpriteSheetPrivate'])
  @overload(WAIT['Qt3DExtras.QAbstractSpriteSheetPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DExtras.QAbstractSpriteSheetPrivate'], NoneType)
  def __init__(
      self,
      d: Qt3DExtras.QAbstractSpriteSheetPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QAbstractSpriteSheet::QAbstractSpriteSheet(
    QAbstractSpriteSheetPrivate &d, Qt3DCore::QNode *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Parameters
    ----------

    d : Qt3DExtras.QAbstractSpriteSheetPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QAbstractSpriteSheet::QAbstractSpriteSheet(
    #      QAbstractSpriteSheetPrivate &d, Qt3DCore::QNode *parent)
    self._noteCreation(QAbstractSpriteSheet, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheetC1ERNS_27QAbstractSprit'
        'eSheetPrivateEPN8Qt3DCore5QNodeE',
        self._addressOf(d), self._addressOf(parent),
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

  @overload(WAIT['Qt3DRender.QAbstractTexture'])
  @overload(NoneType)
  def textureChanged(
      self,
      texture: Optional[Qt3DRender.QAbstractTexture],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractSpriteSheet::textureChanged(Qt3DRender::
    QAbstractTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Parameters
    ----------

    texture : Optional[Qt3DRender.QAbstractTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QAbstractSpriteSheet::textureChanged(Qt3DRender::
    #      QAbstractTexture *texture)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet14textureChangedEPN10Qt'
        '3DRender16QAbstractTextureE',
        self._addressOf(texture),
    )

  @overload(int)
  def currentIndexChanged(self, currentIndex: int) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractSpriteSheet::currentIndexChanged(int currentIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.
    """
    #  void Qt3DExtras::QAbstractSpriteSheet::currentIndexChanged(int
    #      currentIndex)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet19currentIndexChangedEi',
        currentIndex,
    )

  def d_func(self) -> Optional[Qt3DExtras.QAbstractSpriteSheetPrivate]:
    """
    Calls Qt's 'QAbstractSpriteSheetPrivate
    *Qt3DExtras::QAbstractSpriteSheet::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html#d_func

    Returns
    -------

    Optional[Qt3DExtras.QAbstractSpriteSheetPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractSpriteSheetPrivate
    #      *Qt3DExtras::QAbstractSpriteSheet::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet6d_funcEv',
    )
    return Qt3DExtras.QAbstractSpriteSheetPrivate._cuteAt(address)

  def textureTransform(self) -> QMatrix3x3:
    """
    Calls Qt's 'QMatrix3x3
    Qt3DExtras::QAbstractSpriteSheet::textureTransform() const'. Written by
    hand on 2026-12-07: QMatrix3x3, Qt's name for QGenericMatrix<3, 3,
    float>, has a cute class written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Returns
    -------

    QMatrix3x3
      A new cute QMatrix3x3 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix3x3 Qt3DExtras::QAbstractSpriteSheet::textureTransform() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras20QAbstractSpriteSheet16textureTransformEv',
    )
    from ..QtGui import QMatrix3x3
    return QMatrix3x3._cuteOwning(address)

  @overload(WAIT['QMatrix3x3'])
  def textureTransformChanged(self, textureTransform: QMatrix3x3) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QAbstractSpriteSheet::textureTransformChanged(const
    QMatrix3x3 &textureTransform)': emits the signal. Written by hand on
    2026-12-07: QMatrix3x3, Qt's name for QGenericMatrix<3, 3, float>, has
    a cute class written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractspritesheet.html

    Parameters
    ----------

    textureTransform : QMatrix3x3
      Passed on as a value: Qt reads the C++ QMatrix3x3, which stays
      Python's own.
    """
    #  void Qt3DExtras::QAbstractSpriteSheet::textureTransformChanged(const
    #      QMatrix3x3 &textureTransform)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QAbstractSpriteSheet23textureTransformChang'
        'edERK14QGenericMatrixILi3ELi3EfE',
        self._valueOf(textureTransform),
    )
