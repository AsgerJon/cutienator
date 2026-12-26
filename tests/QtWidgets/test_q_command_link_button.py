"""
TestQCommandLinkButton asks each function of QCommandLinkButton what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QPaintEvent
from cutienator.QtWidgets import QApplication, QCommandLinkButton
from cutienator.QtWidgets import QStyleOptionButton, QWidget

from tests.charon_test import CharonTest


class TestQCommandLinkButton(CharonTest):
  """The functions of QCommandLinkButton."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommandLinkButton()
    self.other = QCommandLinkButton()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCommandLinkButton::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCommandLinkButton.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCommandLinkButton.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCommandLinkButton.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCommandLinkButton.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCommandLinkButton::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QCommandLinkButton::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QCommandLinkButton::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(172, 41))
    self.assertAnswer(other.sizeHint(), QSize(172, 41))

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QCommandLinkButton::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), 40)
    self.assertAnswer(other.heightForWidth(3), 40)

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QCommandLinkButton::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(172, 32))
    self.assertAnswer(other.minimumSizeHint(), QSize(172, 32))

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QCommandLinkButton::setDescription(const QString &description)
    one.setDescription('Hello World')
    self.assertAnswer(one.description(), 'Hello World')
    self.assertAnswer(one.sizeHint(), QSize(172, 60))
    other.setDescription('abcdefgh')
    self.assertAnswer(other.description(), 'abcdefgh')
    self.assertAnswer(other.sizeHint(), QSize(172, 60))

  def test_made(self) -> None:
    """What a new QCommandLinkButton answers."""
    #  QCommandLinkButton::QCommandLinkButton(QWidget *parent)
    parent = QWidget()
    made = QCommandLinkButton(parent)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QCommandLinkButton(parent2)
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QCommandLinkButton()
    #  QCommandLinkButton::QCommandLinkButton(const QString &text, QWidget
    #      *parent)
    parent3 = QWidget()
    made = QCommandLinkButton('Hello World', parent3)
    self.assertAnswer(made.text(), 'Hello World')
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QCommandLinkButton('abcdefgh', parent4)
    self.assertAnswer(made.text(), 'abcdefgh')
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QCommandLinkButton('Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    #  QCommandLinkButton::QCommandLinkButton(const QString &text, const
    #      QString &description, QWidget *parent)
    parent5 = QWidget()
    made = QCommandLinkButton('Hello World', 'abcdefgh', parent5)
    self.assertAnswer(made.description(), 'abcdefgh')
    self.assertAnswer(made.sizeHint(), QSize(172, 60))
    self.assertAnswer(made.text(), 'Hello World')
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent6 = QWidget()
    made = QCommandLinkButton('abcdefgh', 'x=1; y=2', parent6)
    self.assertAnswer(made.description(), 'x=1; y=2')
    self.assertAnswer(made.sizeHint(), QSize(172, 60))
    self.assertAnswer(made.text(), 'abcdefgh')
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
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QCommandLinkButton('Hello World', 'abcdefgh')
    self.assertAnswer(made.description(), 'abcdefgh')
    self.assertAnswer(made.sizeHint(), QSize(172, 60))
    self.assertAnswer(made.text(), 'Hello World')

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QCommandLinkButton::initStyleOption(QStyleOptionButton *option)
    #      const
    option = QStyleOptionButton()
    one.initStyleOption(option)
    option = QStyleOptionButton()
    other.initStyleOption(option)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCommandLinkButton::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QCommandLinkButton::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

class TestQCommandLinkButtonOfQt(TestQCommandLinkButton):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
