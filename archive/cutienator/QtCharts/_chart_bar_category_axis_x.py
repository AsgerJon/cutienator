"""
ChartBarCategoryAxisX binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/chartbarcategoryaxisx_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ChartBarCategoryAxisX to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QStringList
from ..QtWidgets import QGraphicsItem
from . import HorizontalAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QSizeF
  from . import QBarCategoryAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBarCategoryAxis = WAIT['QtCharts:QBarCategoryAxis']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChartBarCategoryAxisX(HorizontalAxis):
  """
  The cute side of Qt's ChartBarCategoryAxisX: a plain Python object standing
  in front of one C++ ChartBarCategoryAxisX.

  It is built on the cute 'HorizontalAxis', as Qt's ChartBarCategoryAxisX is
  built on Qt's HorizontalAxis, and has everything that class has.

  What exists
  -----------

  Every function of Qt's ChartBarCategoryAxisX that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr', 'sizeHint',
  'calculateLayout', 'updateGeometry', 'createCategoryLabels',
  'handleCategoriesChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's ChartBarCategoryAxisX that Python can
  read are attributes, 1 in all: 'm_categoriesAxis'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ChartBarCategoryAxisX::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int ChartBarCategoryAxisX::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'ChartBarCategoryAxisX::~ChartBarCategoryAxisX()': the destructor:
    Python never removes a C++ ChartBarCategoryAxisX.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ChartBarCategoryAxisX is created at the first use, not by
    'ChartBarCategoryAxisX(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ChartBarCategoryAxisX.
  - Qt tells when it has removed the C++ ChartBarCategoryAxisX. Every call on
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
    Calls Qt's 'QString ChartBarCategoryAxisX::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#tr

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
    #  QString ChartBarCategoryAxisX::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN21ChartBarCategoryAxisX2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartBarCategoryAxisX'

  #  What C++ makes a ChartBarCategoryAxisX of, unasked, where a
  #  ChartBarCategoryAxisX is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  ChartBarCategoryAxisX is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QBarCategoryAxis',)

  #  A C++ ChartBarCategoryAxisX Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ChartBarCategoryAxisX'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ChartBarCategoryAxisX, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_categoriesAxis = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categoriesAxis.GET
  def _getM_categoriesAxis(self) -> Optional[QBarCategoryAxis]:
    """
    Reads Qt's data member 'QBarCategoryAxis *
    ChartBarCategoryAxisX::m_categoriesAxis'.
    """
    #  reads the data member QBarCategoryAxis *
    #      ChartBarCategoryAxisX::m_categoriesAxis
    address = self.uglySide.call(
        'ritual_get_21ChartBarCategoryAxisX16m_categoriesAxis',
    )
    from . import QBarCategoryAxis
    return QBarCategoryAxis._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ChartBarCategoryAxisX::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ChartBarCategoryAxisX::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21ChartBarCategoryAxisX10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(Qt.SizeHint, QSizeF)
  def sizeHint(self, which: Qt.SizeHint, constraint: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF ChartBarCategoryAxisX::sizeHint(Qt::SizeHint which,
    const QSizeF &constraint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF ChartBarCategoryAxisX::sizeHint(Qt::SizeHint which, const
    #      QSizeF &constraint) const
    ritual = (
        'ritual_ZNK21ChartBarCategoryAxisX8sizeHintEN2Qt8SizeHintERK6QSizeF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21ChartBarCategoryAxisX8sizeHintEN2Qt8SizeHintERK6'
          'QSizeF')
    address = self.uglySide.call(
        ritual, which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def calculateLayout(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> ChartBarCategoryAxisX::calculateLayout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#calculateLayout

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> ChartBarCategoryAxisX::calculateLayout() const
    ritual = 'ritual_ZNK21ChartBarCategoryAxisX15calculateLayoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21ChartBarCategoryAxisX15calculateLayoutEv'
    address = self.uglySide.call(ritual)
    return QList[float]._cuteOwning(address)

  @overload(QList[float])
  def createCategoryLabels(self, layout: QList[float]) -> QStringList:
    """
    Calls Qt's 'QStringList ChartBarCategoryAxisX::createCategoryLabels(const
    QList<qreal> &layout) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#createCategoryLabels

    Parameters
    ----------

    layout : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList ChartBarCategoryAxisX::createCategoryLabels(const
    #      QList<qreal> &layout) const
    address = self.uglySide.call(
        'ritual_ZNK21ChartBarCategoryAxisX20createCategoryLabelsERK5QListId'
        'E',
        self._valueOf(layout),
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categoriesAxis.SET
  def _setM_categoriesAxis(self, value: QBarCategoryAxis) -> None:
    """
    Writes Qt's data member 'QBarCategoryAxis *
    ChartBarCategoryAxisX::m_categoriesAxis'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBarCategoryAxis
    if not isinstance(value, (QBarCategoryAxis, NoneType)):
      raise TypeException(
          'm_categoriesAxis', value, QBarCategoryAxis, NoneType)
    #  writes the data member QBarCategoryAxis *
    #      ChartBarCategoryAxisX::m_categoriesAxis
    self.uglySide.call(
        'ritual_set_21ChartBarCategoryAxisX16m_categoriesAxis',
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

  @overload(QBarCategoryAxis)
  @overload(NoneType)
  @overload(QBarCategoryAxis, QGraphicsItem)
  @overload(QBarCategoryAxis, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      axis: Optional[QBarCategoryAxis],
      item: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'ChartBarCategoryAxisX::ChartBarCategoryAxisX(QBarCategoryAxis *axis,
    QGraphicsItem *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#ChartBarCategoryAxisX

    Parameters
    ----------

    axis : Optional[QBarCategoryAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  ChartBarCategoryAxisX::ChartBarCategoryAxisX(QBarCategoryAxis *axis,
    #      QGraphicsItem *item)
    self._noteCreation(ChartBarCategoryAxisX, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN21ChartBarCategoryAxisXC1EP16QBarCategoryAxisP13QGraphics'
        'Item',
        self._addressOf(axis), self._addressOf(item, 'QGraphicsItem'),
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

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void ChartBarCategoryAxisX::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#updateGeometry
    """
    #  void ChartBarCategoryAxisX::updateGeometry()
    ritual = 'ritual_ZN21ChartBarCategoryAxisX14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21ChartBarCategoryAxisX14updateGeometryEv'
    self.uglySide.call(ritual)

  def handleCategoriesChanged(self) -> None:
    """
    Calls Qt's 'void ChartBarCategoryAxisX::handleCategoriesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartbarcategoryaxisx.html#handleCategoriesChanged
    """
    #  void ChartBarCategoryAxisX::handleCategoriesChanged()
    self.uglySide.call(
        'ritual_ZN21ChartBarCategoryAxisX23handleCategoriesChangedEv',
    )
