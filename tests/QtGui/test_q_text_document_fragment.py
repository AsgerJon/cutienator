"""
TestQTextDocumentFragment asks each function of QTextDocumentFragment what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextCursor, QTextDocument
from cutienator.QtGui import QTextDocumentFragment

from tests.charon_test import CharonTest


class TestQTextDocumentFragment(CharonTest):
  """The functions of QTextDocumentFragment."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextDocumentFragment()
    self.other = QTextDocumentFragment()

  def test_from_plain_text(self) -> None:
    """What 'fromPlainText' answers."""
    #  QTextDocumentFragment QTextDocumentFragment::fromPlainText(const
    #      QString &plainText)
    given = QTextDocumentFragment.fromPlainText('Hello World')
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'Hello World')
    self.assertAnswer(given.toRawText(), 'Hello World')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->Hello World<'
        '!--EndFragment--></p></body></html>')
    given = QTextDocumentFragment.fromPlainText('abcdefgh')
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'abcdefgh')
    self.assertAnswer(given.toRawText(), 'abcdefgh')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->abcdefgh<!--'
        'EndFragment--></p></body></html>')

  def test_from_html(self) -> None:
    """What 'fromHtml' answers."""
    #  QTextDocumentFragment QTextDocumentFragment::fromHtml(const QString
    #      &html, const QTextDocument *resourceProvider)
    resourceProvider = QTextDocument()
    given = QTextDocumentFragment.fromHtml('Hello World', resourceProvider)
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'Hello World')
    self.assertAnswer(given.toRawText(), 'Hello World')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->Hello World<'
        '!--EndFragment--></p></body></html>')
    resourceProvider2 = QTextDocument()
    given = QTextDocumentFragment.fromHtml('abcdefgh', resourceProvider2)
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'abcdefgh')
    self.assertAnswer(given.toRawText(), 'abcdefgh')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->abcdefgh<!--'
        'EndFragment--></p></body></html>')
    given = QTextDocumentFragment.fromHtml('Hello World')
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'Hello World')
    self.assertAnswer(given.toRawText(), 'Hello World')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->Hello World<'
        '!--EndFragment--></p></body></html>')

  def test_from_markdown(self) -> None:
    """What 'fromMarkdown' answers."""
    #  QTextDocumentFragment QTextDocumentFragment::fromMarkdown(const
    #      QString &markdown, QTextDocument::MarkdownFeatures features)
    given = QTextDocumentFragment.fromMarkdown(
        'Hello World', QTextDocument.MarkdownFeatures.MarkdownNoHTML)
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'Hello World')
    self.assertAnswer(given.toRawText(), 'Hello World')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:6px; margin-bottom:6px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->Hello World<'
        '!--EndFragment--></p></body></html>')
    given = QTextDocumentFragment.fromMarkdown(
        'abcdefgh', QTextDocument.MarkdownFeatures.MarkdownDialectGitHub)
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'abcdefgh')
    self.assertAnswer(given.toRawText(), 'abcdefgh')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:6px; margin-bottom:6px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->abcdefgh<!--'
        'EndFragment--></p></body></html>')
    given = QTextDocumentFragment.fromMarkdown('Hello World')
    self.assertIs(type(given), QTextDocumentFragment)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.toPlainText(), 'Hello World')
    self.assertAnswer(given.toRawText(), 'Hello World')
    self.assertAnswer(
        given.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style=" margin-t'
        'op:6px; margin-bottom:6px; margin-left:0px; margin-right:0px; -qt-'
        'block-indent:0; text-indent:0px;"><!--StartFragment-->Hello World<'
        '!--EndFragment--></p></body></html>')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QTextDocumentFragment::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_to_plain_text(self) -> None:
    """What 'toPlainText' answers."""
    one, other = self.one, self.other
    #  QString QTextDocumentFragment::toPlainText() const
    self.assertAnswer(one.toPlainText(), '')
    self.assertAnswer(other.toPlainText(), '')

  def test_to_raw_text(self) -> None:
    """What 'toRawText' answers."""
    one, other = self.one, self.other
    #  QString QTextDocumentFragment::toRawText() const
    self.assertAnswer(one.toRawText(), '')
    self.assertAnswer(other.toRawText(), '')

  def test_to_html(self) -> None:
    """What 'toHtml' answers."""
    one, other = self.one, self.other
    #  QString QTextDocumentFragment::toHtml() const
    self.assertAnswer(one.toHtml(), '')
    self.assertAnswer(other.toHtml(), '')

  def test_to_markdown(self) -> None:
    """What 'toMarkdown' answers."""
    one, other = self.one, self.other
    #  QString
    #      QTextDocumentFragment::toMarkdown(QTextDocument::MarkdownFeatures
    #      features) const
    self.assertAnswer(
        one.toMarkdown(QTextDocument.MarkdownFeatures.MarkdownNoHTML), '')
    self.assertAnswer(
        other.toMarkdown(
            QTextDocument.MarkdownFeatures.MarkdownDialectGitHub),
        '')
    self.assertAnswer(one.toMarkdown(), '')

  def test_made(self) -> None:
    """What a new QTextDocumentFragment answers."""
    one, other = self.one, self.other
    #  QTextDocumentFragment::QTextDocumentFragment()
    made = QTextDocumentFragment()
    #  QTextDocumentFragment::QTextDocumentFragment(const QTextDocument
    #      *document)
    document3 = QTextDocument()
    made = QTextDocumentFragment(document3)
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style="-qt-parag'
        'raph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0p'
        'x; margin-right:0px; -qt-block-indent:0; text-indent:0px;"><br /><'
        '!--EndFragment--></p></body></html>')
    document4 = QTextDocument()
    made = QTextDocumentFragment(document4)
    self.assertAnswer(
        made.toHtml(),
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.or'
        'g/TR/REC-html40/strict.dtd">\n<html><head><meta name="qrichtext" c'
        'ontent="1" /><meta charset="utf-8" /><style type="text/css">\np, l'
        'i { white-space: pre-wrap; }\nhr { height: 1px; border-width: 0; }'
        '\nli.unchecked::marker { content: "\\2610"; }\nli.checked::marker '
        '{ content: "\\2612"; }\n</style></head><body>\n<p style="-qt-parag'
        'raph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0p'
        'x; margin-right:0px; -qt-block-indent:0; text-indent:0px;"><br /><'
        '!--EndFragment--></p></body></html>')
    #  QTextDocumentFragment::QTextDocumentFragment(const QTextCursor &range)
    made = QTextDocumentFragment(QTextCursor())
    made = QTextDocumentFragment(QTextCursor())
    #  QTextDocumentFragment::QTextDocumentFragment(const
    #      QTextDocumentFragment &rhs)
    made = QTextDocumentFragment(other)
    made = QTextDocumentFragment(one)
