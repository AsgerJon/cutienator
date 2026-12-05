"""
Qt3DRender::QLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qlayer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLayer(Qt3DCore.QComponent):
  """
  The cute side of Qt's Qt3DRender::QLayer: a plain Python object standing in
  front of one C++ Qt3DRender::QLayer.

  It is built on the cute 'Qt3DCore::QComponent', as Qt's Qt3DRender::QLayer
  is built on Qt's Qt3DCore::QComponent, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QLayer that has a ritual and that Python
  can call so far, 6 names in all: 'metaObject', 'tr', 'recursive',
  'setRecursive', 'recursiveChanged', 'd_func'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QLayer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Qt3DRender::QLayer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QLayer::~QLayer()': the destructor: Python never
    removes a C++ Qt3DRender::QLayer.
  - Qt's 'const QLayerPrivate *Qt3DRender::QLayer::d_func() const': takes in
    Python what 'QLayerPrivate *Qt3DRender::QLayer::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QLayer is created at the first use, not by
    'Qt3DRender::QLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QLayer.
  - Qt tells when it has removed the C++ Qt3DRender::QLayer. Every call on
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
    Calls Qt's 'QString Qt3DRender::QLayer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#tr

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
    #  QString Qt3DRender::QLayer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6QLayer2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QLayer'
  #  The signals Qt declares in Qt3DRender::QLayer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('recursiveChanged',)

  #  A C++ Qt3DRender::QLayer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QLayer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::QLayer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QLayer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6QLayer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def recursive(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QLayer::recursive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#recursive
    """
    #  bool Qt3DRender::QLayer::recursive() const
    return self.uglySide.call('ritual_ZNK10Qt3DRender6QLayer9recursiveEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setRecursive(self, recursive: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::QLayer::setRecursive(bool recursive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayer.html#setRecursive

    Parameters
    ----------

    recursive : bool
      Passed on as it is.
    """
    #  void Qt3DRender::QLayer::setRecursive(bool recursive)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6QLayer12setRecursiveEb', recursive,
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
    'Qt3DRender::QLayer::QLayer(Qt3DCore::QNode *parent)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#QLayer

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QLayer::QLayer(Qt3DCore::QNode *parent)
    self._noteCreation(QLayer, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6QLayerC1EPN8Qt3DCore5QNodeE',
        self._addressOf(parent),
    ))

  @overload(WAIT['Qt3DRender.QLayerPrivate'])
  @overload(WAIT['Qt3DRender.QLayerPrivate'], Qt3DCore.QNode)
  @overload(WAIT['Qt3DRender.QLayerPrivate'], NoneType)
  def __init__(
      self,
      dd: Qt3DRender.QLayerPrivate,
      parent: Optional[Qt3DCore.QNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'Qt3DRender::QLayer::QLayer(QLayerPrivate
    &dd, Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#QLayer

    Parameters
    ----------

    dd : Qt3DRender.QLayerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QLayer::QLayer(QLayerPrivate &dd, Qt3DCore::QNode *parent)
    self._noteCreation(QLayer, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6QLayerC1ERNS_13QLayerPrivateEPN8Qt3DCore5QNo'
        'deE',
        self._addressOf(dd), self._addressOf(parent),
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

  def recursiveChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::QLayer::recursiveChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayer.html#recursiveChanged
    """
    #  void Qt3DRender::QLayer::recursiveChanged()
    self.uglySide.call('ritual_ZN10Qt3DRender6QLayer16recursiveChangedEv')

  def d_func(self) -> Optional[Qt3DRender.QLayerPrivate]:
    """
    Calls Qt's 'QLayerPrivate *Qt3DRender::QLayer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qlayer.html#d_func

    Returns
    -------

    Optional[Qt3DRender.QLayerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayerPrivate *Qt3DRender::QLayer::d_func()
    address = self.uglySide.call('ritual_ZN10Qt3DRender6QLayer6d_funcEv')
    return Qt3DRender.QLayerPrivate._cuteAt(address)


#  Qt's 'QList<Qt3DRender::QLayer *>': the list of Qt3DRender::QLayer, which
#  'QList[QLayer]' gives. It is made here, so that there is one as soon as
#  there can be a Qt3DRender::QLayer.
QList.createSpecialization(
    QLayer, 'address',
    make='ritual_list_make_Qt3DRender__QLayer_ptr',
    add='ritual_list_add_Qt3DRender__QLayer_ptr',
    size='ritual_list_size_Qt3DRender__QLayer_ptr',
    at='ritual_list_at_Qt3DRender__QLayer_ptr',
    drop='ritual_list_drop_Qt3DRender__QLayer_ptr',
)
