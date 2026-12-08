"""
QQuickLayerItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottieVectorImageHelpers/6.12.0/QtLottieVectorImageHelpers/private/qquicklayeritem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLayerItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4
  from ..QtQuick import QQuickItemPrivate

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLayerItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLayerItem: a plain Python object standing in
  front of one C++ QQuickLayerItem.

  What exists
  -----------

  Every function of Qt's QQuickLayerItem that has a ritual and that Python
  can call so far, 6 names in all: 'metaObject', 'tr', 'd_func',
  'transformMatrix', 'itemChange', 'transformMatrixChanged'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickLayerItem that Python can read are attributes, 2 in all:
  'm_transformDirty', 'm_transform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickLayerItem::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickLayerItem::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickItemPrivate *QQuickLayerItem::d_func() const': takes in
    Python what 'QQuickItemPrivate *QQuickLayerItem::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickLayerItem is created at the first use, not by
    'QQuickLayerItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLayerItem.
  - Qt tells when it has removed the C++ QQuickLayerItem. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickLayerItem::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklayeritem.html#tr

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
    #  QString QQuickLayerItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtLottieVectorImageHelpers',
        'ritual_ZN15QQuickLayerItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLayerItem'
  #  The signals Qt declares in QQuickLayerItem, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('transformMatrixChanged',)

  #  What C++ makes a QQuickLayerItem of, unasked, where a QQuickLayerItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQuickLayerItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QQuickLayerItem Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLayerItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLayerItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_transformDirty = Field()
  m_transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transformDirty.GET
  def _getM_transformDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLayerItem::m_transformDirty'.
    """
    #  reads the data member bool QQuickLayerItem::m_transformDirty
    return self.uglySide.call(
        'ritual_get_15QQuickLayerItem16m_transformDirty',
    )

  @m_transform.GET
  def _getM_transform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QQuickLayerItem::m_transform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickLayerItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMatrix4x4 QQuickLayerItem::m_transform
    address = self.uglySide.call('ritual_get_15QQuickLayerItem11m_transform')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickLayerItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklayeritem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLayerItem::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuickLayerItem10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transformDirty.SET
  def _setM_transformDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLayerItem::m_transformDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_transformDirty', value, bool)
    #  writes the data member bool QQuickLayerItem::m_transformDirty
    self.uglySide.call(
        'ritual_set_15QQuickLayerItem16m_transformDirty', value,
    )

  @m_transform.SET
  def _setM_transform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QQuickLayerItem::m_transform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_transform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QQuickLayerItem::m_transform
    self.uglySide.call(
        'ritual_set_15QQuickLayerItem11m_transform', self._valueOf(value),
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickLayerItem::QQuickLayerItem(QQuickItem *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayeritem.html#QQuickLayerItem

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickLayerItem::QQuickLayerItem(QQuickItem *parent)
    self._noteCreation(QQuickLayerItem, lambda: Rituals.callFrom(
        'QtLottieVectorImageHelpers',
        'ritual_ZN15QQuickLayerItemC1EP10QQuickItem',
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

  def d_func(self) -> Optional[QQuickItemPrivate]:
    """
    Calls Qt's 'QQuickItemPrivate *QQuickLayerItem::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklayeritem.html#d_func

    Returns
    -------

    Optional[QQuickItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemPrivate *QQuickLayerItem::d_func()
    address = self.uglySide.call('ritual_ZN15QQuickLayerItem6d_funcEv')
    from ..QtQuick import QQuickItemPrivate
    return QQuickItemPrivate._cuteAt(address)

  def transformMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QQuickLayerItem::transformMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayeritem.html#transformMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QQuickLayerItem::transformMatrix()
    address = self.uglySide.call(
        'ritual_ZN15QQuickLayerItem15transformMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickLayerItem::itemChange(ItemChange change, const
    ItemChangeData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklayeritem.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickLayerItem::itemChange(ItemChange change, const
    #      ItemChangeData &a1)
    ritual = (
        'ritual_ZN15QQuickLayerItem10itemChangeEN10QQuickItem10ItemChangeER'
        'KNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QQuickLayerItem10itemChangeEN10QQuickItem10ItemCh'
          'angeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def transformMatrixChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLayerItem::transformMatrixChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklayeritem.html#transformMatrixChanged
    """
    #  void QQuickLayerItem::transformMatrixChanged()
    self.uglySide.call(
        'ritual_ZN15QQuickLayerItem22transformMatrixChangedEv',
    )
