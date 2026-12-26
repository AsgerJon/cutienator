"""
TestQItemDelegate asks each function of QItemDelegate what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QModelIndex, QObject, QRect
from cutienator.QtCore import QSize, QSizeF, QStringList, QStringListModel
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QColor, QFont, QImage, QPainter, QPalette
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QItemDelegate
from cutienator.QtWidgets import QStyleOptionViewItem, QWidget

from tests.charon_test import CharonTest


class TestQItemDelegate(CharonTest):
  """The functions of QItemDelegate."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemDelegate()
    self.other = QItemDelegate()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemDelegate::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QItemDelegate.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QItemDelegate.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QItemDelegate.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemDelegate.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_selected_pixmap(self) -> None:
    """What 'selectedPixmap' answers."""
    #  QPixmap QItemDelegate::selectedPixmap(const QPixmap &pixmap, const
    #      QPalette &palette, bool enabled)
    given = QItemDelegate.selectedPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QPalette(QColor(12, 34, 56)),
        True)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 178 0 38 0 178 38 0 0 216 8 24 77 140 70 73 '
                b'6 6 43 ')))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = QItemDelegate.selectedPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QPalette(QColor(200, 100, 50)),
        False)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 1 40 28 35 80 178 178 216 0 0 38 ')))
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemDelegate::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_has_clipping(self) -> None:
    """What 'hasClipping' answers."""
    one, other = self.one, self.other
    #  bool QItemDelegate::hasClipping() const
    self.assertAnswer(one.hasClipping(), True)
    self.assertAnswer(other.hasClipping(), True)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QItemDelegate::sizeHint(const QStyleOptionViewItem &option,
    #      const QModelIndex &index) const
    self.assertAnswer(
        one.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))
    self.assertAnswer(
        other.sizeHint(QStyleOptionViewItem(), QModelIndex()), QSize(0, 12))

  def test_create_editor(self) -> None:
    """What 'createEditor' answers."""
    one, other = self.one, self.other
    #  QWidget *QItemDelegate::createEditor(QWidget *parent, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    parent = QWidget()
    self.assertIsNone(
        one.createEditor(parent, QStyleOptionViewItem(), QModelIndex()))
    parent2 = QWidget()
    self.assertIsNone(
        other.createEditor(parent2, QStyleOptionViewItem(), QModelIndex()))

  def test_item_editor_factory(self) -> None:
    """What 'itemEditorFactory' answers."""
    one, other = self.one, self.other
    #  QItemEditorFactory *QItemDelegate::itemEditorFactory() const
    self.assertIsNone(one.itemEditorFactory())
    self.assertIsNone(other.itemEditorFactory())

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRect QItemDelegate::rect(const QStyleOptionViewItem &option, const
    #      QModelIndex &index, int role) const
    self.assertAnswer(
        one.rect(QStyleOptionViewItem(), QModelIndex(), 2),
        QRect(0, 0, 0, 0))
    self.assertAnswer(
        other.rect(QStyleOptionViewItem(), QModelIndex(), 3),
        QRect(0, 0, 0, 0))

  def test_decoration(self) -> None:
    """What 'decoration' answers."""
    one, other = self.one, self.other
    #  QPixmap QItemDelegate::decoration(const QStyleOptionViewItem &option,
    #      const QVariant &variant) const
    given = one.decoration(QStyleOptionViewItem(), QVariant(5))
    self.assertIs(type(given), QPixmap)
    given = other.decoration(QStyleOptionViewItem(), QVariant('12'))
    self.assertIs(type(given), QPixmap)

  def test_text_rectangle(self) -> None:
    """What 'textRectangle' answers."""
    one, other = self.one, self.other
    #  QRect QItemDelegate::textRectangle(QPainter *painter, const QRect
    #      &rect, const QFont &font, const QString &text) const
    painter = QPainter(QPixmap(40, 30))
    one.textRectangle(
        painter,
        QRect(2, 3, 40, 30),
        QFont('Hello World', 12),
        'Hello World')
    painter2 = QPainter(QPixmap(40, 30))
    other.textRectangle(
        painter2,
        QRect(-5, 10, 25, 15),
        QFont('abcdefgh', 9, 75),
        'abcdefgh')

  def test_set_clipping(self) -> None:
    """What 'setClipping' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setClipping(bool clip)
    one.setClipping(True)
    other.setClipping(False)
    self.assertAnswer(other.hasClipping(), False)

  def test_set_editor_data(self) -> None:
    """What 'setEditorData' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setEditorData(QWidget *editor, const QModelIndex
    #      &index) const
    editor = QWidget()
    one.setEditorData(editor, QModelIndex())
    editor2 = QWidget()
    other.setEditorData(editor2, QModelIndex())

  def test_set_model_data(self) -> None:
    """What 'setModelData' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::setModelData(QWidget *editor, QAbstractItemModel
    #      *model, const QModelIndex &index) const
    editor = QWidget()
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModelData(editor, model, QModelIndex())
    editor2 = QWidget()
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModelData(editor2, model2, QModelIndex())

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  QStyleOptionViewItem QItemDelegate::setOptions(const QModelIndex
    #      &index, const QStyleOptionViewItem &option) const
    given = one.setOptions(QModelIndex(), QStyleOptionViewItem())
    self.assertIs(type(given), QStyleOptionViewItem)
    given = other.setOptions(QModelIndex(), QStyleOptionViewItem())
    self.assertIs(type(given), QStyleOptionViewItem)

  def test_made(self) -> None:
    """What a new QItemDelegate answers."""
    #  QItemDelegate::QItemDelegate(QObject *parent)
    parent = QObject()
    made = QItemDelegate(parent)
    parent2 = QObject()
    made = QItemDelegate(parent2)
    made = QItemDelegate()

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::paint(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    painter = QPainter(QPixmap(40, 30))
    one.paint(painter, QStyleOptionViewItem(), QModelIndex())
    painter2 = QPainter(QPixmap(40, 30))
    other.paint(painter2, QStyleOptionViewItem(), QModelIndex())

  def test_update_editor_geometry(self) -> None:
    """What 'updateEditorGeometry' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::updateEditorGeometry(QWidget *editor, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    editor = QWidget()
    one.updateEditorGeometry(editor, QStyleOptionViewItem(), QModelIndex())
    editor2 = QWidget()
    other.updateEditorGeometry(
        editor2, QStyleOptionViewItem(), QModelIndex())

  def test_draw_display(self) -> None:
    """What 'drawDisplay' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::drawDisplay(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QRect &rect, const QString
    #      &text) const
    painter = QPainter(QPixmap(40, 30))
    one.drawDisplay(
        painter, QStyleOptionViewItem(), QRect(2, 3, 40, 30), 'Hello World')
    painter2 = QPainter(QPixmap(40, 30))
    other.drawDisplay(
        painter2, QStyleOptionViewItem(), QRect(-5, 10, 25, 15), 'abcdefgh')

  def test_draw_decoration(self) -> None:
    """What 'drawDecoration' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::drawDecoration(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QRect &rect, const QPixmap
    #      &pixmap) const
    painter = QPainter(QPixmap(40, 30))
    one.drawDecoration(
        painter,
        QStyleOptionViewItem(),
        QRect(2, 3, 40, 30),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawDecoration(
        painter2,
        QStyleOptionViewItem(),
        QRect(-5, 10, 25, 15),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_draw_focus(self) -> None:
    """What 'drawFocus' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::drawFocus(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QRect &rect) const
    painter = QPainter(QPixmap(40, 30))
    one.drawFocus(painter, QStyleOptionViewItem(), QRect(2, 3, 40, 30))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawFocus(painter2, QStyleOptionViewItem(), QRect(-5, 10, 25, 15))

  def test_draw_check(self) -> None:
    """What 'drawCheck' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::drawCheck(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QRect &rect, Qt::CheckState
    #      state) const
    painter = QPainter(QPixmap(40, 30))
    one.drawCheck(
        painter,
        QStyleOptionViewItem(),
        QRect(2, 3, 40, 30),
        Qt.CheckState.PartiallyChecked)
    painter2 = QPainter(QPixmap(40, 30))
    other.drawCheck(
        painter2,
        QStyleOptionViewItem(),
        QRect(-5, 10, 25, 15),
        Qt.CheckState.Checked)

  def test_draw_background(self) -> None:
    """What 'drawBackground' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::drawBackground(QPainter *painter, const
    #      QStyleOptionViewItem &option, const QModelIndex &index) const
    painter = QPainter(QPixmap(40, 30))
    one.drawBackground(painter, QStyleOptionViewItem(), QModelIndex())
    painter2 = QPainter(QPixmap(40, 30))
    other.drawBackground(painter2, QStyleOptionViewItem(), QModelIndex())

  def test_do_layout(self) -> None:
    """What 'doLayout' answers."""
    one, other = self.one, self.other
    #  void QItemDelegate::doLayout(const QStyleOptionViewItem &option, QRect
    #      *checkRect, QRect *iconRect, QRect *textRect, bool hint) const
    checkRect = QRect(2, 3, 40, 30)
    iconRect = QRect(-5, 10, 25, 15)
    textRect = QRect(20, 8, 12, 60)
    one.doLayout(QStyleOptionViewItem(), checkRect, iconRect, textRect, True)
    self.assertAnswer(checkRect, QRect(0, 0, 46, 60))
    self.assertAnswer(iconRect, QRect(46, 0, 31, 60))
    self.assertAnswer(textRect, QRect(77, 0, 18, 60))
    checkRect = QRect(-5, 10, 25, 15)
    iconRect = QRect(20, 8, 12, 60)
    textRect = QRect(2, 3, 40, 30)
    other.doLayout(
        QStyleOptionViewItem(), checkRect, iconRect, textRect, False)
    self.assertAnswer(checkRect, QRect(3, -7, 25, 15))
    self.assertAnswer(iconRect, QRect(31, 0, 12, 60))
    self.assertAnswer(textRect, QRect(49, 0, -49, 0))

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QItemDelegate::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)

  def test_editor_event(self) -> None:
    """What 'editorEvent' answers."""
    one, other = self.one, self.other
    #  bool QItemDelegate::editorEvent(QEvent *event, QAbstractItemModel
    #      *model, const QStyleOptionViewItem &option, const QModelIndex
    #      &index)
    event = QEvent(QEvent.Type.EnabledChange)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertAnswer(
        one.editorEvent(event, model, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.Leave)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertAnswer(
        other.editorEvent(
            event, model2, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.EnabledChange)
    model3 = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertAnswer(
        one.editorEvent(
            event, model3, QStyleOptionViewItem(), QModelIndex()),
        False)
    event = QEvent(QEvent.Type.Leave)
    model4 = QStringListModel(QStringList(['x', 'gh']))
    self.assertAnswer(
        other.editorEvent(
            event, model4, QStyleOptionViewItem(), QModelIndex()),
        False)

class TestQItemDelegateOfQt(TestQItemDelegate):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
