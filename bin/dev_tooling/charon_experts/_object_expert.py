"""ObjectExpert says which objects Charon makes, and hands over."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from . import MakingExpert, SampleExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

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

  An object Qt alone makes is asked of its holder, as the legend of a QChart
  of 'QChart().legend()'; 'holders.txt' has a line for each such class.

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
      'QWindow': ('QWindow()',),
      'QUndoCommand': ("QUndoCommand('Hello World')",
                       "QUndoCommand('abcdefgh')"),
      'QWaylandCompositor': ('QWaylandCompositor()',),
      'QGraphicsRectItem': (
          'QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))',),
      'QGraphicsWidget': ('QGraphicsWidget()',),
      #  One that draws on something of its own.
      'QPainter': (('QPainter(QPixmap(40, 30))',
                    'QPainter(new QPixmap(40, 30))'),),
  }

  #  Where no object that stands for the class is handed over: Qt reads it as
  #  one of the class that is asked.
  __exact_names__ = frozenset(('QSensorReading',))

  #  Private Variables
  __making_expert__ = None  # type: Optional[MakingExpert]
  __known_holders__ = None  # type: Optional[Dict[str, List[str]]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHolders(self) -> Dict[str, List[str]]:
    """Gives what 'holders.txt' says, by the class of Qt: how the holder is
    made, or nothing where the call needs none, the call, and the type C++
    says it gives."""
    if self.__known_holders__ is None:
      path = os.path.join(
          os.path.dirname(os.path.abspath(__file__)), 'holders.txt')
      with open(path, encoding='utf-8') as file:
        rows = [[each.strip() for each in line.split(' | ')]
                for line in file if ' | ' in line and line[0] != '#']
      self.__known_holders__ = {row[0]: row[1:] for row in rows}
    return self.__known_holders__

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

  def findSpare(self, qtClass: str) -> List[Dict[str, Any]]:
    """Gives the ways to an object of a class that is not simply made: from
    its holder, or in its place one of the nearest class built on it. Each is
    what the test and the twin are to know of it."""
    out = []
    if qtClass in self.getHolders():
      made, call, gives, *cpp = self.getHolders()[qtClass]
      if not cpp:
        #  What a call gives on the way is an address.
        asked = SampleExpert.writeCpp(call).replace(').', ')->')
        cpp = ['%s%s' % ('*' if gives.endswith('*') else '', (
            '(new %s)->%s' % (SampleExpert.writeCpp(made), asked)
            if made else asked))]
      words = 'one', 'other'
      asking = '%sHolder.' + call.replace('%', '%%') if made and (
          'HOLDER' not in call) else call.replace('HOLDER', '%sHolder')
      out.append({
          'holders': {'%sHolder' % word: made for word in words if made},
          'objects': {word: asking % word if made else call
                      for word in words},
          'cppObjects': {word: cpp[0] for word in words},
          'cppHow': 'auto ' if gives[-1] not in '*&' else 'auto &',
          'objectClass': qtClass})
    cuteClass = self.__making_expert__.findCuteClass(qtClass)
    if cuteClass is not None and qtClass not in self.__stand_ins__:
      made = self.__making_expert__.findStandIns(cuteClass)
      if made:
        pairs = [*zip(('one', 'other'), (made[0], made[-1]))]
        out.append({
            'holders': {}, 'cppHow': '',
            'objects': {word: text for word, (text, _) in pairs},
            'cppObjects': {word: text for word, (_, text) in pairs},
            'objectClass': self.findClassName(made[0][1])})
    return out

  def findHanded(self, qtClass: str, turn: int) -> Optional[Pair]:
    """Gives the object handed over for the address of one of a class, or
    None where Charon has none. 'turn' says which of them."""
    texts = self.__handed_objects__.get(
        qtClass, ()) or self.__stand_ins__.get(qtClass, ())
    if texts:
      text = texts[turn % len(texts)]
      return text if isinstance(text, tuple) else (
          text, SampleExpert.writeCpp(text))
    cuteClass = self.__making_expert__.findCuteClass(qtClass)
    if cuteClass is None or not MakingExpert.isObjectClass(cuteClass) or (
        qtClass in self.__exact_names__):
      return None
    made = self.__making_expert__.findMakings(cuteClass)
    if not made:
      made = self.__making_expert__.findStandIns(cuteClass)
    return made[turn % len(made)] if made else None
