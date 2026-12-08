"""
QQuickMaterialProgressBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2MaterialStyleImpl/6.12.0/QtQuickControls2MaterialStyleImpl/private/qquickmaterialprogressbar_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickMaterialProgressBar to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor
  from ..QtQuick import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMaterialProgressBar(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickMaterialProgressBar: a plain Python object
  standing in front of one C++ QQuickMaterialProgressBar.

  What exists
  -----------

  Every function of Qt's QQuickMaterialProgressBar that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'color', 'setColor',
  'progress', 'setProgress', 'isIndeterminate', 'setIndeterminate',
  'itemChange', 'updatePaintNode'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QQuickMaterialProgressBar that Python can read are attributes, 3 in
  all: 'm_color', 'm_progress', 'm_indeterminate'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickMaterialProgressBar::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickMaterialProgressBar::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickMaterialProgressBar; 1 leans on 'vtable for
  QQuickMaterialProgressBar', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuickMaterialProgressBar is created at the first use, not by
    'QQuickMaterialProgressBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMaterialProgressBar.
  - Qt tells when it has removed the C++ QQuickMaterialProgressBar. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickMaterialProgressBar that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMaterialProgressBar'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMaterialProgressBar, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_color = Field()
  m_progress = Field()
  m_indeterminate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickMaterialProgressBar::m_color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickMaterialProgressBar. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickMaterialProgressBar::m_color
    address = self.uglySide.call(
        'ritual_get_25QQuickMaterialProgressBar7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_progress.GET
  def _getM_progress(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickMaterialProgressBar::m_progress'.
    """
    #  reads the data member qreal QQuickMaterialProgressBar::m_progress
    return self.uglySide.call(
        'ritual_get_25QQuickMaterialProgressBar10m_progress',
    )

  @m_indeterminate.GET
  def _getM_indeterminate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMaterialProgressBar::m_indeterminate'.
    """
    #  reads the data member bool QQuickMaterialProgressBar::m_indeterminate
    return self.uglySide.call(
        'ritual_get_25QQuickMaterialProgressBar15m_indeterminate',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickMaterialProgressBar::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickMaterialProgressBar::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickMaterialProgressBar10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickMaterialProgressBar::color() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickMaterialProgressBar::color() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickMaterialProgressBar5colorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def progress(self) -> float:
    """
    Calls Qt's 'qreal QQuickMaterialProgressBar::progress() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#progress
    """
    #  qreal QQuickMaterialProgressBar::progress() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickMaterialProgressBar8progressEv',
    )

  def isIndeterminate(self) -> bool:
    """
    Calls Qt's 'bool QQuickMaterialProgressBar::isIndeterminate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#isIndeterminate
    """
    #  bool QQuickMaterialProgressBar::isIndeterminate() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickMaterialProgressBar15isIndeterminateEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickMaterialProgressBar::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QQuickMaterialProgressBar::m_color
    self.uglySide.call(
        'ritual_set_25QQuickMaterialProgressBar7m_color',
        self._valueOf(value),
    )

  @m_progress.SET
  def _setM_progress(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickMaterialProgressBar::m_progress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_progress', value, int, float)
    #  writes the data member qreal QQuickMaterialProgressBar::m_progress
    self.uglySide.call(
        'ritual_set_25QQuickMaterialProgressBar10m_progress', value,
    )

  @m_indeterminate.SET
  def _setM_indeterminate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickMaterialProgressBar::m_indeterminate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_indeterminate', value, bool)
    #  writes the data member bool QQuickMaterialProgressBar::m_indeterminate
    self.uglySide.call(
        'ritual_set_25QQuickMaterialProgressBar15m_indeterminate', value,
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickMaterialProgressBar::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickMaterialProgressBar::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN25QQuickMaterialProgressBar8setColorERK6QColor',
        self._valueOf(color),
    )

  @overload(float)
  def setProgress(self, progress: float) -> None:
    """
    Calls Qt's 'void QQuickMaterialProgressBar::setProgress(qreal progress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#setProgress

    Parameters
    ----------

    progress : float
      Passed on as it is.
    """
    #  void QQuickMaterialProgressBar::setProgress(qreal progress)
    self.uglySide.call(
        'ritual_ZN25QQuickMaterialProgressBar11setProgressEd', progress,
    )

  @overload(bool)
  def setIndeterminate(self, indeterminate: bool) -> None:
    """
    Calls Qt's 'void QQuickMaterialProgressBar::setIndeterminate(bool
    indeterminate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#setIndeterminate

    Parameters
    ----------

    indeterminate : bool
      Passed on as it is.
    """
    #  void QQuickMaterialProgressBar::setIndeterminate(bool indeterminate)
    self.uglySide.call(
        'ritual_ZN25QQuickMaterialProgressBar16setIndeterminateEb',
        indeterminate,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickMaterialProgressBar::QQuickMaterialProgressBar(QQuickItem
    *parent)': leans on 'vtable for QQuickMaterialProgressBar', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickMaterialProgressBar.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickMaterialProgressBar::QQuickMaterialProgressBar(QQuickItem "
        "*parent)': leans on 'vtable for QQuickMaterialProgressBar', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      data: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickMaterialProgressBar::itemChange(ItemChange change,
    const ItemChangeData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    data : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickMaterialProgressBar::itemChange(ItemChange change, const
    #      ItemChangeData &data)
    ritual = (
        'ritual_ZN25QQuickMaterialProgressBar10itemChangeEN10QQuickItem10It'
        'emChangeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMaterialProgressBar10itemChangeEN10QQuickIt'
          'em10ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(data))

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      oldNode: Optional[QSGNode],
      a1: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickMaterialProgressBar::updatePaintNode(QSGNode
    *oldNode, UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialprogressbar.html#updatePaintNode

    Parameters
    ----------

    oldNode : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickMaterialProgressBar::updatePaintNode(QSGNode *oldNode,
    #      UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN25QQuickMaterialProgressBar15updatePaintNodeEP7QSGNodePN1'
        '0QQuickItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickMaterialProgressBar15updatePaintNodeEP7QSGN'
          'odePN10QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(oldNode, 'QSGNode'), self._addressOf(a1),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)
