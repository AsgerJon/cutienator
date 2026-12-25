"""ObjectExpert says which objects Charon makes, and hands over."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import FrozenSet, Optional, Tuple


class ObjectExpert:
  """
  Says which objects stand for a class no object is made of, as a
  QPushButton for QAbstractButton, and which object is handed over where a
  function takes the address of one, as a QWidget for 'QWidget *'.

    ObjectExpert().findStandIns('QAbstractButton')
    ObjectExpert().findHanded('QAction', 0)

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
  __left_classes__ = None  # type: Optional[FrozenSet[str]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLeftClasses(self) -> FrozenSet[str]:
    """Gives the class files 'meant_so.txt' leaves to the hand as a whole:
    no object of such a class is handed over."""
    if self.__left_classes__ is None:
      path = os.path.join(
          os.path.dirname(os.path.abspath(__file__)), 'meant_so.txt')
      with open(path, encoding='utf-8') as file:
        self.__left_classes__ = frozenset(
            line.split(' | ')[0].strip() for line in file
            if line.split(' | ')[1:2] == ['*'])
    return self.__left_classes__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findStandIns(self, qtClass: str) -> Tuple[str, ...]:
    """Gives the texts of the objects that stand for a class, or none."""
    return self.__stand_ins__.get(qtClass, ())

  @staticmethod
  def findClassName(text: str) -> str:
    """Gives the class of the object a text makes, as 'QBuffer()'. A maker
    like 'QImage.fromData(...)' gives one of the class it is asked of."""
    return text.partition('(')[0].partition('.')[0]

  def findHanded(self, qtClass: str, turn: int) -> str:
    """Gives the text of the object handed over for the address of one of a
    class, or '' where Charon has none. 'turn' says which of them."""
    texts = self.__handed_objects__.get(
        qtClass, ()) or self.__stand_ins__.get(qtClass, ())
    if texts:
      return texts[turn % len(texts)]
    from cutienator.QtCore import QObject
    for home in ('QtCore', 'QtGui', 'QtWidgets'):
      cuteClass = getattr(
          importlib.import_module('cutienator.%s' % home), qtClass, None)
      if isinstance(cuteClass, type) and issubclass(cuteClass, QObject):
        path = '/'.join(cuteClass.__module__.split('.')[1:]) + '.py'
        return '' if path in self.getLeftClasses() else '%s()' % qtClass
    return ''
