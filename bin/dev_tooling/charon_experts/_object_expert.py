"""ObjectExpert says which objects Charon makes, and hands over."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import MakingExpert, SampleExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  Pair = Tuple[str, str]


class ObjectExpert:
  """
  Says which objects stand for a class no object is made of, as a
  QPushButton for QAbstractButton, and which object is handed over where a
  function takes the address of one, as a QWidget for 'QWidget *'.

    expert = ObjectExpert()
    expert.setMakingExpert(makingExpert)
    expert.findStandIns('QAbstractButton')
    expert.findHanded('QAction', 0)

  Those written here are what a program would take; for any other class
  'MakingExpert' finds one. Each is given as Python writes it and as C++.

  In C++ an object that is handed over is never removed by the twin: Qt may
  take it over, and does so in Python too.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The objects a program would use the functions of an abstract class on.
  __stand_ins__ = {
      'QAbstractItemModel': (
          "QStringListModel(QStringList(['a', 'bc', 'def']))",
          "QStringListModel(QStringList(['x', 'gh']))"),
      'QAbstractListModel': (
          "QStringListModel(QStringList(['a', 'bc', 'def']))",
          "QStringListModel(QStringList(['x', 'gh']))"),
      'QAbstractProxyModel': ('QIdentityProxyModel()',),
      'QAbstractAnimation': ('QPauseAnimation(100)', 'QPauseAnimation(250)'),
      'QAnimationGroup': ('QSequentialAnimationGroup()',),
      'QIODevice': ('QBuffer()',),
      'QPaintDevice': ('QPicture()',),
      'QAbstractButton': ("QPushButton('Hello World')", "QPushButton('a')"),
      'QAbstractItemView': ('QListView()',),
      'QLayout': ('QHBoxLayout()',),
      'QLayoutItem': ('QSpacerItem(40, 30)', 'QSpacerItem(25, 15)'),
      'QStyle': ('QCommonStyle()',),
      'QGraphicsItem': (
          'QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))',
          'QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))'),
      'QAbstractGraphicsShapeItem': (
          'QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))',
          'QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))'),
      'QGraphicsObject': ("QGraphicsTextItem('Hello World')",
                          "QGraphicsTextItem('abcdefgh')"),
      'QGraphicsLayoutItem': ('QGraphicsWidget()',),
      'QGraphicsLayout': ('QGraphicsLinearLayout()',),
      'QGraphicsEffect': ('QGraphicsBlurEffect()',),
      'QGraphicsTransform': ('QGraphicsScale()',),
      'QAbstractItemDelegate': ('QStyledItemDelegate()',),
      'QValidator': ('QIntValidator(2, 40)', 'QIntValidator(-3, 7)'),
  }
  #  What is handed over for the address of an object, where it is not simply
  #  a new one of the class.
  __handed_objects__ = {
      'QAction': ("QAction('Hello World')", "QAction('abcdefgh')"),
      'QListWidgetItem': ("QListWidgetItem('Hello World')",
                          "QListWidgetItem('abcdefgh')"),
      'QTableWidgetItem': ("QTableWidgetItem('Hello World')",
                           "QTableWidgetItem('abcdefgh')"),
      'QTreeWidgetItem': ("QTreeWidgetItem(QStringList(['a', 'bc']))",
                          "QTreeWidgetItem(QStringList(['x', 'gh']))"),
      'QStandardItem': ("QStandardItem('Hello World')",
                        "QStandardItem('abcdefgh')"),
      'QSpacerItem': ('QSpacerItem(40, 30)', 'QSpacerItem(25, 15)'),
      'QHeaderView': ('QHeaderView(Qt.Orientation.Horizontal)',),
      'QMimeData': ('QMimeData()',),
      'QGraphicsRectItem': (
          'QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))',),
      'QGraphicsWidget': ('QGraphicsWidget()',),
  }

  #  Private Variables
  __making_expert__ = None  # type: Optional[MakingExpert]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setMakingExpert(self, makingExpert: MakingExpert) -> None:
    """Takes the one that finds how the objects of a class are made."""
    self.__making_expert__ = makingExpert

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findClassName(cpp: str) -> str:
    """Gives the class of the object a text of C++ makes, as 'QBuffer' of
    'QBuffer()'."""
    return cpp.partition('(')[0]

  def findStandIns(self, qtClass: str) -> Tuple[Pair, ...]:
    """Gives the objects that stand for a class, or none for one a program
    can make objects of."""
    texts = self.__stand_ins__.get(qtClass, ())
    if texts:
      return (*((each, SampleExpert.writeCpp(each)) for each in texts),)
    cuteClass = self.__making_expert__.findCuteClass(qtClass)
    if cuteClass is None or not MakingExpert.isAbstract(cuteClass):
      return ()
    return self.__making_expert__.findStandIns(cuteClass)

  def findHanded(self, qtClass: str, turn: int) -> Optional[Pair]:
    """Gives the object handed over for the address of one of a class, or
    None where Charon has none. 'turn' says which of them."""
    texts = self.__handed_objects__.get(
        qtClass, ()) or self.__stand_ins__.get(qtClass, ())
    if texts:
      text = texts[turn % len(texts)]
      return text, SampleExpert.writeCpp(text)
    cuteClass = self.__making_expert__.findCuteClass(qtClass)
    if cuteClass is None or not MakingExpert.isObjectClass(cuteClass):
      return None
    made = self.__making_expert__.findMakings(cuteClass)
    if not made and MakingExpert.isAbstract(cuteClass):
      made = self.__making_expert__.findStandIns(cuteClass)
    return made[turn % len(made)] if made else None
