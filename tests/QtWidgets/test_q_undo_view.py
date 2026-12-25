"""
TestQUndoView asks each function of QUndoView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtGui import QIcon, QUndoGroup, QUndoStack
from cutienator.QtWidgets import QApplication, QUndoView, QWidget

from tests.charon_test import CharonTest


class TestQUndoView(CharonTest):
  """The functions of QUndoView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUndoView()
    self.other = QUndoView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QUndoView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QUndoView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QUndoView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QUndoView.tr('Hello World'), 'Hello World')
    self.assertAnswer(QUndoView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QUndoView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_stack(self) -> None:
    """What 'stack' answers."""
    one, other = self.one, self.other
    #  QUndoStack *QUndoView::stack() const
    self.assertIsNone(one.stack())
    self.assertIsNone(other.stack())

  def test_group(self) -> None:
    """What 'group' answers."""
    one, other = self.one, self.other
    #  QUndoGroup *QUndoView::group() const
    self.assertIsNone(one.group())
    self.assertIsNone(other.group())

  def test_empty_label(self) -> None:
    """What 'emptyLabel' answers."""
    one, other = self.one, self.other
    #  QString QUndoView::emptyLabel() const
    self.assertAnswer(one.emptyLabel(), '<empty>')
    self.assertAnswer(other.emptyLabel(), '<empty>')

  def test_clean_icon(self) -> None:
    """What 'cleanIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QUndoView::cleanIcon() const
    given = one.cleanIcon()
    self.assertIs(type(given), QIcon)
    given = other.cleanIcon()
    self.assertIs(type(given), QIcon)

  def test_set_empty_label(self) -> None:
    """What 'setEmptyLabel' answers."""
    one, other = self.one, self.other
    #  void QUndoView::setEmptyLabel(const QString &label)
    one.setEmptyLabel('Hello World')
    self.assertAnswer(one.emptyLabel(), 'Hello World')
    other.setEmptyLabel('abcdefgh')
    self.assertAnswer(other.emptyLabel(), 'abcdefgh')

  def test_set_clean_icon(self) -> None:
    """What 'setCleanIcon' answers."""
    one, other = self.one, self.other
    #  void QUndoView::setCleanIcon(const QIcon &icon)
    one.setCleanIcon(QIcon())
    other.setCleanIcon(QIcon())

  def test_set_stack(self) -> None:
    """What 'setStack' answers."""
    one, other = self.one, self.other
    #  void QUndoView::setStack(QUndoStack *stack)
    stack = QUndoStack()
    one.setStack(stack)
    stack2 = QUndoStack()
    other.setStack(stack2)

  def test_set_group(self) -> None:
    """What 'setGroup' answers."""
    one, other = self.one, self.other
    #  void QUndoView::setGroup(QUndoGroup *group)
    group = QUndoGroup()
    one.setGroup(group)
    group2 = QUndoGroup()
    other.setGroup(group2)

  def test_made(self) -> None:
    """What a new QUndoView answers."""
    #  QUndoView::QUndoView(QWidget *parent)
    parent = QWidget()
    made = QUndoView(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QUndoView(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QUndoView()
    #  QUndoView::QUndoView(QUndoStack *stack, QWidget *parent)
    stack3 = QUndoStack()
    parent3 = QWidget()
    made = QUndoView(stack3, parent3)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    stack4 = QUndoStack()
    parent4 = QWidget()
    made = QUndoView(stack4, parent4)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    stack5 = QUndoStack()
    made = QUndoView(stack5)
    #  QUndoView::QUndoView(QUndoGroup *group, QWidget *parent)
    group3 = QUndoGroup()
    parent5 = QWidget()
    made = QUndoView(group3, parent5)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    group4 = QUndoGroup()
    parent6 = QWidget()
    made = QUndoView(group4, parent6)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    group5 = QUndoGroup()
    made = QUndoView(group5)
