"""
QGraphicsSceneIndexPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicssceneindex_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsSceneIndexPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QPainterPath, QTransform
  from . import QGraphicsItem, QGraphicsScene, QGraphicsSceneIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsScene = WAIT['QGraphicsScene']
  QPainterPath = WAIT['QPainterPath']
  QRectF = WAIT['QRectF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsSceneIndexPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGraphicsSceneIndexPrivate: a plain Python object
  standing in front of one C++ QGraphicsSceneIndexPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QGraphicsSceneIndexPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsSceneIndexPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'init',
  'itemCollidesWithPath', 'recursive_items_helper', 'items_helper'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsSceneIndexPrivate that Python can read are attributes, 1 in all:
  'scene'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsSceneIndex *QGraphicsSceneIndexPrivate::q_func()
    const': takes in Python what 'QGraphicsSceneIndex
    *QGraphicsSceneIndexPrivate::q_func()' takes.
  - Qt's 'QGraphicsSceneIndexPrivate::~QGraphicsSceneIndexPrivate()': the
    destructor: Python never removes a C++ QGraphicsSceneIndexPrivate.

  What to expect
  --------------

  - The C++ QGraphicsSceneIndexPrivate is created at the first use, not by
    'QGraphicsSceneIndexPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsSceneIndexPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGraphicsItem, QPainterPath, Qt.ItemSelectionMode)
  @overload(NoneType, QPainterPath, Qt.ItemSelectionMode)
  def itemCollidesWithPath(
      item: Optional[QGraphicsItem],
      path: QPainterPath,
      mode: Qt.ItemSelectionMode,
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsSceneIndexPrivate::itemCollidesWithPath(const
    QGraphicsItem *item, const QPainterPath &path, Qt::ItemSelectionMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    mode : Qt.ItemSelectionMode
      Passed on as its number.
    """
    #  bool QGraphicsSceneIndexPrivate::itemCollidesWithPath(const
    #      QGraphicsItem *item, const QPainterPath &path,
    #      Qt::ItemSelectionMode mode)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN26QGraphicsSceneIndexPrivate20itemCollidesWithPathEPK13QG'
        'raphicsItemRK12QPainterPathN2Qt17ItemSelectionModeE',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
        CuteMixin._valueOf(path), mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsSceneIndexPrivate'

  #  What C++ makes a QGraphicsSceneIndexPrivate of, unasked, where a
  #  QGraphicsSceneIndexPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QGraphicsSceneIndexPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QGraphicsScene',)

  #  A C++ QGraphicsSceneIndexPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsSceneIndexPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsSceneIndexPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  scene = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scene.GET
  def _getScene(self) -> Optional[QGraphicsScene]:
    """
    Reads Qt's data member 'QGraphicsScene *
    QGraphicsSceneIndexPrivate::scene'.
    """
    #  reads the data member QGraphicsScene *
    #      QGraphicsSceneIndexPrivate::scene
    address = self.uglySide.call(
        'ritual_get_26QGraphicsSceneIndexPrivate5scene',
    )
    from . import QGraphicsScene
    return QGraphicsScene._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scene.SET
  def _setScene(self, value: QGraphicsScene) -> None:
    """
    Writes Qt's data member 'QGraphicsScene *
    QGraphicsSceneIndexPrivate::scene'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsScene
    if not isinstance(value, (QGraphicsScene, NoneType)):
      raise TypeException('scene', value, QGraphicsScene, NoneType)
    #  writes the data member QGraphicsScene *
    #      QGraphicsSceneIndexPrivate::scene
    self.uglySide.call(
        'ritual_set_26QGraphicsSceneIndexPrivate5scene',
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

  @overload(QGraphicsScene)
  @overload(NoneType)
  def __init__(self, scene: Optional[QGraphicsScene]) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate(QGraphicsScene
    *scene)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html

    Parameters
    ----------

    scene : Optional[QGraphicsScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGraphicsSceneIndexPrivate::QGraphicsSceneIndexPrivate(QGraphicsScene
    #      *scene)
    self._noteCreation(QGraphicsSceneIndexPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN26QGraphicsSceneIndexPrivateC1EP14QGraphicsScene',
        self._addressOf(scene),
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

  def q_func(self) -> Optional[QGraphicsSceneIndex]:
    """
    Calls Qt's 'QGraphicsSceneIndex *QGraphicsSceneIndexPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsSceneIndex]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsSceneIndex *QGraphicsSceneIndexPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QGraphicsSceneIndexPrivate6q_funcEv',
    )
    from . import QGraphicsSceneIndex
    return QGraphicsSceneIndex._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QGraphicsSceneIndexPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html#init
    """
    #  void QGraphicsSceneIndexPrivate::init()
    self.uglySide.call('ritual_ZN26QGraphicsSceneIndexPrivate4initEv')

  @overload(
      QGraphicsItem, QRectF, int, object, QTransform, Qt.ItemSelectionMode,
      float, object,
  )
  @overload(
      QGraphicsItem, QRectF, NoneType, object, QTransform,
      Qt.ItemSelectionMode, float, object,
  )
  @overload(
      NoneType, QRectF, int, object, QTransform, Qt.ItemSelectionMode, float,
      object,
  )
  @overload(
      NoneType, QRectF, NoneType, object, QTransform, Qt.ItemSelectionMode,
      float, object,
  )
  def recursive_items_helper(
      self,
      item: Optional[QGraphicsItem],
      exposeRect: QRectF,
      intersect: Optional[int],
      items: object,
      viewTransform: QTransform,
      mode: Qt.ItemSelectionMode,
      parentOpacity: float,
      intersectData: object,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsSceneIndexPrivate::recursive_items_helper(QGraphicsItem *item,
    QRectF exposeRect, QGraphicsSceneIndexIntersector intersect,
    QList<QGraphicsItem *> *items, const QTransform &viewTransform,
    Qt::ItemSelectionMode mode, qreal parentOpacity, const void
    *intersectData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exposeRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    intersect : Optional[int]
      The address of a 'bool (*)(const QGraphicsItem *, const QRectF &,
      Qt::ItemSelectionMode, const QTransform &, const void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    items : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    viewTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    mode : Qt.ItemSelectionMode
      Passed on as its number.

    parentOpacity : float
      Passed on as it is.

    intersectData : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QGraphicsSceneIndexPrivate::recursive_items_helper(QGraphicsItem
    #      *item, QRectF exposeRect, QGraphicsSceneIndexIntersector
    #      intersect, QList<QGraphicsItem *> *items, const QTransform
    #      &viewTransform, Qt::ItemSelectionMode mode, qreal parentOpacity,
    #      const void *intersectData) const
    items = self._memoryOf(items, ctypes.c_void_p, True)
    intersectData = self._memoryOf(intersectData, None, False)
    self.uglySide.call(
        'ritual_ZNK26QGraphicsSceneIndexPrivate22recursive_items_helperEP13'
        'QGraphicsItem6QRectFPFbPKS0_RKS2_N2Qt17ItemSelectionModeERK10QTran'
        'sformPKvEP5QListIS1_ESB_S8_dSD_',
        self._addressOf(item, 'QGraphicsItem'), self._valueOf(exposeRect),
        intersect, items[0], self._valueOf(viewTransform), mode.value,
        parentOpacity, intersectData[0],
    )

  @overload(
      QRectF, int, object, QTransform, Qt.ItemSelectionMode, Qt.SortOrder,
      object,
  )
  @overload(
      QRectF, NoneType, object, QTransform, Qt.ItemSelectionMode,
      Qt.SortOrder, object,
  )
  def items_helper(
      self,
      rect: QRectF,
      intersect: Optional[int],
      items: object,
      viewTransform: QTransform,
      mode: Qt.ItemSelectionMode,
      order: Qt.SortOrder,
      intersectData: object,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsSceneIndexPrivate::items_helper(const QRectF
    &rect, QGraphicsSceneIndexIntersector intersect, QList<QGraphicsItem *>
    *items, const QTransform &viewTransform, Qt::ItemSelectionMode mode,
    Qt::SortOrder order, const void *intersectData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicssceneindexprivate.html#items_helper

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    intersect : Optional[int]
      The address of a 'bool (*)(const QGraphicsItem *, const QRectF &,
      Qt::ItemSelectionMode, const QTransform &, const void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    items : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    viewTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    mode : Qt.ItemSelectionMode
      Passed on as its number.

    order : Qt.SortOrder
      Passed on as its number.

    intersectData : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QGraphicsSceneIndexPrivate::items_helper(const QRectF &rect,
    #      QGraphicsSceneIndexIntersector intersect, QList<QGraphicsItem *>
    #      *items, const QTransform &viewTransform, Qt::ItemSelectionMode
    #      mode, Qt::SortOrder order, const void *intersectData) const
    items = self._memoryOf(items, ctypes.c_void_p, True)
    intersectData = self._memoryOf(intersectData, None, False)
    self.uglySide.call(
        'ritual_ZNK26QGraphicsSceneIndexPrivate12items_helperERK6QRectFPFbP'
        'K13QGraphicsItemS2_N2Qt17ItemSelectionModeERK10QTransformPKvEP5QLi'
        'stIPS3_ESA_S7_NS6_9SortOrderESC_',
        self._valueOf(rect), intersect, items[0],
        self._valueOf(viewTransform), mode.value, order.value,
        intersectData[0],
    )
