"""
TestQGraphicsTextItem asks each function of QGraphicsTextItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, QRectF, QVariant, Qt
from cutienator.QtGui import QColor, QFocusEvent, QFont, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QPainter, QPainterPath, QPixmap
from cutienator.QtGui import QTextCursor, QTextDocument
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsSceneContextMenuEvent
from cutienator.QtWidgets import QGraphicsSceneDragDropEvent
from cutienator.QtWidgets import QGraphicsSceneHoverEvent
from cutienator.QtWidgets import QGraphicsSceneMouseEvent, QGraphicsTextItem
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsTextItem(CharonTest):
  """The functions of QGraphicsTextItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsTextItem()
    self.other = QGraphicsTextItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsTextItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsTextItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsTextItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsTextItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsTextItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsTextItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_to_html(self) -> None:
    """What 'toHtml' answers."""
    one, other = self.one, self.other
    #  QString QGraphicsTextItem::toHtml() const
    self.assertAnswer(one.toHtml(), '')
    self.assertAnswer(other.toHtml(), '')

  def test_to_plain_text(self) -> None:
    """What 'toPlainText' answers."""
    one, other = self.one, self.other
    #  QString QGraphicsTextItem::toPlainText() const
    self.assertAnswer(one.toPlainText(), '')
    self.assertAnswer(other.toPlainText(), '')

  def test_default_text_color(self) -> None:
    """What 'defaultTextColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphicsTextItem::defaultTextColor() const
    self.assertAnswer(one.defaultTextColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.defaultTextColor(), QColor(0, 0, 0, 255))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsTextItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsTextItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::isObscuredBy(const QGraphicsItem *item) const
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item), False)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item2), False)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item3), False)
    item4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item4), False)

  def test_opaque_area(self) -> None:
    """What 'opaqueArea' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsTextItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsTextItem::type() const
    self.assertAnswer(one.type(), 8)
    self.assertAnswer(other.type(), 8)

  def test_text_width(self) -> None:
    """What 'textWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsTextItem::textWidth() const
    self.assertAnswer(one.textWidth(), -1.0)
    self.assertAnswer(other.textWidth(), -1.0)

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QGraphicsTextItem::document() const
    self.assertIs(type(one.document()), QTextDocument)
    self.assertIs(type(other.document()), QTextDocument)

  def test_text_interaction_flags(self) -> None:
    """What 'textInteractionFlags' answers."""
    one, other = self.one, self.other
    #  Qt::TextInteractionFlags QGraphicsTextItem::textInteractionFlags()
    #      const
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.NoTextInteraction)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.NoTextInteraction)

  def test_tab_changes_focus(self) -> None:
    """What 'tabChangesFocus' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::tabChangesFocus() const
    self.assertAnswer(one.tabChangesFocus(), False)
    self.assertAnswer(other.tabChangesFocus(), False)

  def test_open_external_links(self) -> None:
    """What 'openExternalLinks' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::openExternalLinks() const
    self.assertAnswer(one.openExternalLinks(), False)
    self.assertAnswer(other.openExternalLinks(), False)

  def test_text_cursor(self) -> None:
    """What 'textCursor' answers."""
    one, other = self.one, self.other
    #  QTextCursor QGraphicsTextItem::textCursor() const
    given = one.textCursor()
    self.assertIs(type(given), QTextCursor)
    given = other.textCursor()
    self.assertIs(type(given), QTextCursor)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsTextItem::inputMethodQuery(Qt::InputMethodQuery
    #      query) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(True))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::supportsExtension(Extension extension) const
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsTextItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_html(self) -> None:
    """What 'setHtml' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setHtml(const QString &html)
    one.setHtml('Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertEqual(len(one.children()), 1)
    other.setHtml('abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertEqual(len(other.children()), 1)

  def test_set_plain_text(self) -> None:
    """What 'setPlainText' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setPlainText(const QString &text)
    one.setPlainText('Hello World')
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    self.assertAnswer(one.toPlainText(), 'Hello World')
    self.assertEqual(len(one.children()), 1)
    other.setPlainText('abcdefgh')
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')
    self.assertAnswer(other.toPlainText(), 'abcdefgh')
    self.assertEqual(len(other.children()), 1)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Hello World'; font-size:12pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    self.assertEqual(len(one.children()), 1)
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        '\'abcdefgh\'; font-size:9pt; font-weight:75; font-style:normal;">'
        '\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-botto'
        'm:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text'
        '-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))
    self.assertEqual(len(other.children()), 1)

  def test_set_default_text_color(self) -> None:
    """What 'setDefaultTextColor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setDefaultTextColor(const QColor &c)
    one.setDefaultTextColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(one.children()), 1)
    other.setDefaultTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(other.children()), 1)

  def test_set_text_width(self) -> None:
    """What 'setTextWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setTextWidth(qreal width)
    one.setTextWidth(1.5)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(one.textWidth(), 1.5)
    self.assertEqual(len(one.children()), 1)
    other.setTextWidth(0.25)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(other.textWidth(), 0.25)
    self.assertEqual(len(other.children()), 1)

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setDocument(QTextDocument *document)
    document = QTextDocument()
    one.setDocument(document)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(one.children()), 1)
    document2 = QTextDocument()
    other.setDocument(document2)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(other.children()), 1)

  def test_set_text_interaction_flags(self) -> None:
    """What 'setTextInteractionFlags' answers."""
    one, other = self.one, self.other
    #  void
    #      QGraphicsTextItem::setTextInteractionFlags(Qt::TextInteractionFlag
    #      s flags)
    one.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertEqual(len(one.children()), 1)
    self.assertAnswer(
        one.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemIsFocusable |
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemAcceptsInputMethod)
    other.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertEqual(len(other.children()), 1)
    self.assertAnswer(
        other.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemIsFocusable |
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemAcceptsInputMethod)

  def test_set_tab_changes_focus(self) -> None:
    """What 'setTabChangesFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setTabChangesFocus(bool b)
    one.setTabChangesFocus(True)
    self.assertAnswer(one.tabChangesFocus(), True)
    other.setTabChangesFocus(False)

  def test_set_open_external_links(self) -> None:
    """What 'setOpenExternalLinks' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setOpenExternalLinks(bool open)
    one.setOpenExternalLinks(True)
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertAnswer(one.openExternalLinks(), True)
    self.assertEqual(len(one.children()), 1)
    other.setOpenExternalLinks(False)
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(other.children()), 1)

  def test_set_text_cursor(self) -> None:
    """What 'setTextCursor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setTextCursor(const QTextCursor &cursor)
    one.setTextCursor(QTextCursor())
    self.assertAnswer(
        one.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(one.children()), 1)
    other.setTextCursor(QTextCursor())
    self.assertAnswer(
        other.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style="-qt-paragraph-type:empty; margin-top:0px; margin-bot'
        'tom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; te'
        'xt-indent:0px;"><br /></p></body></html>')
    self.assertEqual(len(other.children()), 1)

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::setExtension(Extension extension, const
    #      QVariant &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_made(self) -> None:
    """What a new QGraphicsTextItem answers."""
    #  QGraphicsTextItem::QGraphicsTextItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsTextItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsTextItem(parent2)
    made = QGraphicsTextItem()
    #  QGraphicsTextItem::QGraphicsTextItem(const QString &text,
    #      QGraphicsItem *parent)
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsTextItem('Hello World', parent3)
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertEqual(len(made.children()), 1)
    parent4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsTextItem('abcdefgh', parent4)
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">abcdefgh<'
        '/p></body></html>')
    self.assertAnswer(made.toPlainText(), 'abcdefgh')
    self.assertEqual(len(made.children()), 1)
    made = QGraphicsTextItem('Hello World')
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body style=" font-family:'
        "'Sans Serif'; font-size:9pt; font-weight:400; font-style:normal;"
        '">\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px;'
        ' margin-right:0px; -qt-block-indent:0; text-indent:0px;">Hello Wor'
        'ld</p></body></html>')
    self.assertAnswer(made.toPlainText(), 'Hello World')
    self.assertEqual(len(made.children()), 1)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)

  def test_adjust_size(self) -> None:
    """What 'adjustSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::adjustSize()
    one.adjustSize()
    other.adjustSize()

  def test_scene_event(self) -> None:
    """What 'sceneEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsTextItem::sceneEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::mouseMoveEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseMoveEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseReleaseEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseReleaseEvent(event)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void
    #      QGraphicsTextItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
    #      *event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    one.contextMenuEvent(event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    other.contextMenuEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::dragEnterEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragEnterEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragEnterEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragLeaveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragLeaveEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::dragMoveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragMoveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragMoveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::dropEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dropEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dropEvent(event)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_hover_enter_event(self) -> None:
    """What 'hoverEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::hoverEnterEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverEnterEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverEnterEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::hoverMoveEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverMoveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverMoveEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTextItem::hoverLeaveEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverLeaveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverLeaveEvent(event)

class TestQGraphicsTextItemOfQt(TestQGraphicsTextItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
