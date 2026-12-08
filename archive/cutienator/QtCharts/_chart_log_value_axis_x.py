"""
ChartLogValueAxisX binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/chartlogvalueaxisx_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ChartLogValueAxisX to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtWidgets import QGraphicsItem
from . import HorizontalAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QSizeF
  from . import QLogValueAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLogValueAxis = WAIT['QtCharts:QLogValueAxis']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ChartLogValueAxisX(HorizontalAxis):
  """
  The cute side of Qt's ChartLogValueAxisX: a plain Python object standing in
  front of one C++ ChartLogValueAxisX.

  It is built on the cute 'HorizontalAxis', as Qt's ChartLogValueAxisX is
  built on Qt's HorizontalAxis, and has everything that class has.

  What exists
  -----------

  Every function of Qt's ChartLogValueAxisX that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr', 'sizeHint',
  'calculateLayout', 'updateGeometry', 'handleBaseChanged',
  'handleLabelFormatChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's ChartLogValueAxisX that Python can
  read are attributes, 1 in all: 'm_axis'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ChartLogValueAxisX::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int ChartLogValueAxisX::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'ChartLogValueAxisX::~ChartLogValueAxisX()': the destructor: Python
    never removes a C++ ChartLogValueAxisX.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ChartLogValueAxisX is created at the first use, not by
    'ChartLogValueAxisX(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ChartLogValueAxisX.
  - Qt tells when it has removed the C++ ChartLogValueAxisX. Every call on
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
    Calls Qt's 'QString ChartLogValueAxisX::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/chartlogvalueaxisx.html#tr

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
    #  QString ChartLogValueAxisX::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN18ChartLogValueAxisX2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartLogValueAxisX'

  #  A C++ ChartLogValueAxisX Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ChartLogValueAxisX'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ChartLogValueAxisX, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_axis = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axis.GET
  def _getM_axis(self) -> Optional[QLogValueAxis]:
    """
    Reads Qt's data member 'QLogValueAxis * ChartLogValueAxisX::m_axis'.
    """
    #  reads the data member QLogValueAxis * ChartLogValueAxisX::m_axis
    address = self.uglySide.call('ritual_get_18ChartLogValueAxisX6m_axis')
    from . import QLogValueAxis
    return QLogValueAxis._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ChartLogValueAxisX::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/chartlogvalueaxisx.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ChartLogValueAxisX::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18ChartLogValueAxisX10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(Qt.SizeHint, QSizeF)
  def sizeHint(self, which: Qt.SizeHint, constraint: QSizeF) -> QSizeF:
    """
    Calls Qt's 'QSizeF ChartLogValueAxisX::sizeHint(Qt::SizeHint which, const
    QSizeF &constraint) const'.

    Qt's own words: https://doc.qt.io/qt-6/chartlogvalueaxisx.html#sizeHint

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
    #  QSizeF ChartLogValueAxisX::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    ritual = (
        'ritual_ZNK18ChartLogValueAxisX8sizeHintEN2Qt8SizeHintERK6QSizeF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18ChartLogValueAxisX8sizeHintEN2Qt8SizeHintERK6QSi'
          'zeF')
    address = self.uglySide.call(
        ritual, which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def calculateLayout(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> ChartLogValueAxisX::calculateLayout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartlogvalueaxisx.html#calculateLayout

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> ChartLogValueAxisX::calculateLayout() const
    ritual = 'ritual_ZNK18ChartLogValueAxisX15calculateLayoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18ChartLogValueAxisX15calculateLayoutEv'
    address = self.uglySide.call(ritual)
    return QList[float]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axis.SET
  def _setM_axis(self, value: QLogValueAxis) -> None:
    """
    Writes Qt's data member 'QLogValueAxis * ChartLogValueAxisX::m_axis'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLogValueAxis
    if not isinstance(value, (QLogValueAxis, NoneType)):
      raise TypeException('m_axis', value, QLogValueAxis, NoneType)
    #  writes the data member QLogValueAxis * ChartLogValueAxisX::m_axis
    self.uglySide.call(
        'ritual_set_18ChartLogValueAxisX6m_axis', self._addressOf(value),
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

  @overload(QLogValueAxis, QGraphicsItem)
  @overload(QLogValueAxis, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      axis: Optional[QLogValueAxis],
      item: Optional[QGraphicsItem],
  ) -> None:
    """
    Notes what was given, for Qt's
    'ChartLogValueAxisX::ChartLogValueAxisX(QLogValueAxis *axis,
    QGraphicsItem *item)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/chartlogvalueaxisx.html#ChartLogValueAxisX

    Parameters
    ----------

    axis : Optional[QLogValueAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ChartLogValueAxisX::ChartLogValueAxisX(QLogValueAxis *axis,
    #      QGraphicsItem *item)
    self._noteCreation(ChartLogValueAxisX, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN18ChartLogValueAxisXC1EP13QLogValueAxisP13QGraphicsItem',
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
    Calls Qt's 'void ChartLogValueAxisX::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartlogvalueaxisx.html#updateGeometry
    """
    #  void ChartLogValueAxisX::updateGeometry()
    ritual = 'ritual_ZN18ChartLogValueAxisX14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18ChartLogValueAxisX14updateGeometryEv'
    self.uglySide.call(ritual)

  @overload(float)
  def handleBaseChanged(self, base: float) -> None:
    """
    Calls Qt's 'void ChartLogValueAxisX::handleBaseChanged(qreal base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartlogvalueaxisx.html#handleBaseChanged

    Parameters
    ----------

    base : float
      Passed on as it is.
    """
    #  void ChartLogValueAxisX::handleBaseChanged(qreal base)
    self.uglySide.call(
        'ritual_ZN18ChartLogValueAxisX17handleBaseChangedEd', base,
    )

  @overload(str)
  def handleLabelFormatChanged(self, format: str) -> None:
    """
    Calls Qt's 'void ChartLogValueAxisX::handleLabelFormatChanged(const
    QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/chartlogvalueaxisx.html#handleLabelFormatChanged

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void ChartLogValueAxisX::handleLabelFormatChanged(const QString
    #      &format)
    self.uglySide.call(
        'ritual_ZN18ChartLogValueAxisX24handleLabelFormatChangedERK7QString',
        format,
    )
