"""
Qt3DExtras::QSpriteSheet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qspritesheet.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSpriteSheet(Qt3DExtras.QAbstractSpriteSheet):
  """
  The cute side of Qt's Qt3DExtras::QSpriteSheet: a plain Python object
  standing in front of one C++ Qt3DExtras::QSpriteSheet.

  It is built on the cute 'Qt3DExtras::QAbstractSpriteSheet', as Qt's
  Qt3DExtras::QSpriteSheet is built on Qt's Qt3DExtras::QAbstractSpriteSheet,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSpriteSheet that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'sprites',
  'addSprite', 'removeSprite', 'setSprites', 'spritesChanged', 'd_func'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::QSpriteSheet::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DExtras::QSpriteSheet::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DExtras::QSpriteSheet::~QSpriteSheet()': the destructor: Python
    never removes a C++ Qt3DExtras::QSpriteSheet.
  - Qt's 'const QSpriteSheetPrivate *Qt3DExtras::QSpriteSheet::d_func()
    const': takes in Python what 'QSpriteSheetPrivate
    *Qt3DExtras::QSpriteSheet::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSpriteSheet is created at the first use, not by
    'Qt3DExtras::QSpriteSheet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSpriteSheet.
  - Qt tells when it has removed the C++ Qt3DExtras::QSpriteSheet. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString Qt3DExtras::QSpriteSheet::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#tr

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
    #  QString Qt3DExtras::QSpriteSheet::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras12QSpriteSheet2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSpriteSheet'
  #  The signals Qt declares in Qt3DExtras::QSpriteSheet, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('spritesChanged',)

  #  A C++ Qt3DExtras::QSpriteSheet Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QSpriteSheet'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DExtras::QSpriteSheet::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DExtras::QSpriteSheet::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras12QSpriteSheet10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sprites(self) -> QList[Qt3DExtras.QSpriteSheetItem]:
    """
    Calls Qt's 'QList<QSpriteSheetItem *> Qt3DExtras::QSpriteSheet::sprites()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#sprites

    Returns
    -------

    QList[Qt3DExtras.QSpriteSheetItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSpriteSheetItem *> Qt3DExtras::QSpriteSheet::sprites() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras12QSpriteSheet7spritesEv',
    )
    return QList[Qt3DExtras.QSpriteSheetItem]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[WAIT['Qt3DExtras.QSpriteSheetItem']])
  def setSprites(self, sprites: QList[Qt3DExtras.QSpriteSheetItem]) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QSpriteSheet::setSprites(QList<QSpriteSheetItem *> sprites)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#setSprites

    Parameters
    ----------

    sprites : QList[Qt3DExtras.QSpriteSheetItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DExtras::QSpriteSheet::setSprites(QList<QSpriteSheetItem *>
    #      sprites)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet10setSpritesE5QListIPNS_16QSpri'
        'teSheetItemEE',
        self._valueOf(sprites),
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QSpriteSheet::QSpriteSheet(Qt3DCore::QNode *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#QSpriteSheet

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QSpriteSheet::QSpriteSheet(Qt3DCore::QNode *parent)
    self._noteCreation(QSpriteSheet, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras12QSpriteSheetC1EPN8Qt3DCore5QNodeE',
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

  @overload(int, int, int, int)
  def addSprite(
      self,
      x: int,
      y: int,
      width: int,
      height: int,
  ) -> Optional[Qt3DExtras.QSpriteSheetItem]:
    """
    Calls Qt's 'QSpriteSheetItem *Qt3DExtras::QSpriteSheet::addSprite(int x,
    int y, int width, int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#addSprite

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    Returns
    -------

    Optional[Qt3DExtras.QSpriteSheetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpriteSheetItem *Qt3DExtras::QSpriteSheet::addSprite(int x, int y,
    #      int width, int height)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet9addSpriteEiiii',
        x, y, width, height,
    )
    return Qt3DExtras.QSpriteSheetItem._cuteAt(address)

  @overload(WAIT['Qt3DExtras.QSpriteSheetItem'])
  @overload(NoneType)
  def addSprite(self, sprite: Optional[Qt3DExtras.QSpriteSheetItem]) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSpriteSheet::addSprite(QSpriteSheetItem
    *sprite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#addSprite

    Parameters
    ----------

    sprite : Optional[Qt3DExtras.QSpriteSheetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QSpriteSheet::addSprite(QSpriteSheetItem *sprite)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet9addSpriteEPNS_16QSpriteSheetIt'
        'emE',
        self._addressOf(sprite),
    )

  @overload(WAIT['Qt3DExtras.QSpriteSheetItem'])
  @overload(NoneType)
  def removeSprite(
      self,
      sprite: Optional[Qt3DExtras.QSpriteSheetItem],
  ) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSpriteSheet::removeSprite(QSpriteSheetItem
    *sprite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#removeSprite

    Parameters
    ----------

    sprite : Optional[Qt3DExtras.QSpriteSheetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QSpriteSheet::removeSprite(QSpriteSheetItem *sprite)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet12removeSpriteEPNS_16QSpriteShe'
        'etItemE',
        self._addressOf(sprite),
    )

  @overload(QList[WAIT['Qt3DExtras.QSpriteSheetItem']])
  def spritesChanged(
      self,
      sprites: QList[Qt3DExtras.QSpriteSheetItem],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QSpriteSheet::spritesChanged(QList<QSpriteSheetItem *>
    sprites)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#spritesChanged

    Parameters
    ----------

    sprites : QList[Qt3DExtras.QSpriteSheetItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DExtras::QSpriteSheet::spritesChanged(QList<QSpriteSheetItem
    #      *> sprites)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet14spritesChangedE5QListIPNS_16Q'
        'SpriteSheetItemEE',
        self._valueOf(sprites),
    )

  def d_func(self) -> Optional[Qt3DExtras.QSpriteSheetPrivate]:
    """
    Calls Qt's 'QSpriteSheetPrivate *Qt3DExtras::QSpriteSheet::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspritesheet.html#d_func

    Returns
    -------

    Optional[Qt3DExtras.QSpriteSheetPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpriteSheetPrivate *Qt3DExtras::QSpriteSheet::d_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras12QSpriteSheet6d_funcEv',
    )
    return Qt3DExtras.QSpriteSheetPrivate._cuteAt(address)
