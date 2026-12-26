"""
TestQMessageBox asks each function of QMessageBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QRect, QSize, Qt
from cutienator.QtGui import QCloseEvent, QImage, QKeyEvent, QPixmap
from cutienator.QtGui import QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QCheckBox, QMessageBox
from cutienator.QtWidgets import QPushButton, QWidget

from tests.charon_test import CharonTest


class TestQMessageBox(CharonTest):
  """The functions of QMessageBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMessageBox()
    self.other = QMessageBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QMessageBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QMessageBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMessageBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMessageBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMessageBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_standard_icon(self) -> None:
    """What 'standardIcon' answers."""
    #  QPixmap QMessageBox::standardIcon(Icon icon)
    given = QMessageBox.standardIcon(QMessageBox.Icon.Information)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    given = QMessageBox.standardIcon(QMessageBox.Icon.Question)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMessageBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractButton *> QMessageBox::buttons() const
    self.assertEqual(len(one.buttons()), 0)
    self.assertEqual(len(other.buttons()), 0)

  def test_button_role(self) -> None:
    """What 'buttonRole' answers."""
    one, other = self.one, self.other
    #  ButtonRole QMessageBox::buttonRole(QAbstractButton *button) const
    button = QPushButton('Hello World')
    self.assertAnswer(
        one.buttonRole(button), QMessageBox.ButtonRole.InvalidRole)
    button2 = QPushButton('a')
    self.assertAnswer(
        other.buttonRole(button2), QMessageBox.ButtonRole.InvalidRole)

  def test_standard_buttons(self) -> None:
    """What 'standardButtons' answers."""
    one, other = self.one, self.other
    #  StandardButtons QMessageBox::standardButtons() const
    self.assertAnswer(
        one.standardButtons(), QMessageBox.StandardButtons.NoButton)
    self.assertAnswer(
        other.standardButtons(), QMessageBox.StandardButtons.NoButton)

  def test_standard_button(self) -> None:
    """What 'standardButton' answers."""
    one, other = self.one, self.other
    #  StandardButton QMessageBox::standardButton(QAbstractButton *button)
    #      const
    button = QPushButton('Hello World')
    self.assertAnswer(
        one.standardButton(button), QMessageBox.StandardButton.NoButton)
    button2 = QPushButton('a')
    self.assertAnswer(
        other.standardButton(button2), QMessageBox.StandardButton.NoButton)

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QMessageBox::button(StandardButton which) const
    self.assertIsNone(one.button(QMessageBox.StandardButton.Ok))
    self.assertIsNone(other.button(QMessageBox.StandardButton.ButtonMask))

  def test_default_button(self) -> None:
    """What 'defaultButton' answers."""
    one, other = self.one, self.other
    #  QPushButton *QMessageBox::defaultButton() const
    self.assertIsNone(one.defaultButton())
    self.assertIsNone(other.defaultButton())

  def test_escape_button(self) -> None:
    """What 'escapeButton' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QMessageBox::escapeButton() const
    self.assertIsNone(one.escapeButton())
    self.assertIsNone(other.escapeButton())

  def test_clicked_button(self) -> None:
    """What 'clickedButton' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QMessageBox::clickedButton() const
    self.assertIsNone(one.clickedButton())
    self.assertIsNone(other.clickedButton())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QMessageBox::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  Icon QMessageBox::icon() const
    self.assertAnswer(one.icon(), QMessageBox.Icon.NoIcon)
    self.assertAnswer(other.icon(), QMessageBox.Icon.NoIcon)

  def test_icon_pixmap(self) -> None:
    """What 'iconPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QMessageBox::iconPixmap() const
    given = one.iconPixmap()
    self.assertIs(type(given), QPixmap)
    given = other.iconPixmap()
    self.assertIs(type(given), QPixmap)

  def test_text_format(self) -> None:
    """What 'textFormat' answers."""
    one, other = self.one, self.other
    #  Qt::TextFormat QMessageBox::textFormat() const
    self.assertAnswer(one.textFormat(), Qt.TextFormat.AutoText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.AutoText)

  def test_check_box(self) -> None:
    """What 'checkBox' answers."""
    one, other = self.one, self.other
    #  QCheckBox *QMessageBox::checkBox() const
    self.assertIsNone(one.checkBox())
    self.assertIsNone(other.checkBox())

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QMessageBox::testOption(Option option) const
    self.assertAnswer(
        one.testOption(QMessageBox.Option.DontUseNativeDialog), False)
    self.assertAnswer(
        other.testOption(QMessageBox.Option.DontUseNativeDialog), False)
    self.assertAnswer(
        one.testOption(QMessageBox.Option.DontUseNativeDialog), False)
    self.assertAnswer(
        other.testOption(QMessageBox.Option.DontUseNativeDialog), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  Options QMessageBox::options() const
    self.assertAnswer(one.options(), QMessageBox.Options(0))
    self.assertAnswer(other.options(), QMessageBox.Options(0))

  def test_button_text(self) -> None:
    """What 'buttonText' answers."""
    one, other = self.one, self.other
    #  QString QMessageBox::buttonText(int button) const
    self.assertAnswer(one.buttonText(2), '')
    self.assertAnswer(other.buttonText(3), '')

  def test_informative_text(self) -> None:
    """What 'informativeText' answers."""
    one, other = self.one, self.other
    #  QString QMessageBox::informativeText() const
    self.assertAnswer(one.informativeText(), '')
    self.assertAnswer(other.informativeText(), '')

  def test_detailed_text(self) -> None:
    """What 'detailedText' answers."""
    one, other = self.one, self.other
    #  QString QMessageBox::detailedText() const
    self.assertAnswer(one.detailedText(), '')
    self.assertAnswer(other.detailedText(), '')

  def test_set_standard_buttons(self) -> None:
    """What 'setStandardButtons' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setStandardButtons(StandardButtons buttons)
    one.setStandardButtons(QMessageBox.StandardButtons.Ok)
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(one.standardButtons(), QMessageBox.StandardButtons.Ok)
    other.setStandardButtons(QMessageBox.StandardButtons.ButtonMask)
    self.assertEqual(len(other.buttons()), 18)
    self.assertAnswer(
        other.standardButtons(),
        QMessageBox.StandardButtons.Ok |
        QMessageBox.StandardButtons.Save |
        QMessageBox.StandardButtons.SaveAll |
        QMessageBox.StandardButtons.Open |
        QMessageBox.StandardButtons.Yes |
        QMessageBox.StandardButtons.YesToAll |
        QMessageBox.StandardButtons.No |
        QMessageBox.StandardButtons.NoToAll |
        QMessageBox.StandardButtons.Abort |
        QMessageBox.StandardButtons.Retry |
        QMessageBox.StandardButtons.Ignore |
        QMessageBox.StandardButtons.Close |
        QMessageBox.StandardButtons.Cancel |
        QMessageBox.StandardButtons.Discard |
        QMessageBox.StandardButtons.Help |
        QMessageBox.StandardButtons.Apply |
        QMessageBox.StandardButtons.Reset |
        QMessageBox.StandardButtons.RestoreDefaults)

  def test_set_default_button(self) -> None:
    """What 'setDefaultButton' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setDefaultButton(QPushButton *button)
    button = QPushButton()
    one.setDefaultButton(button)
    button2 = QPushButton()
    other.setDefaultButton(button2)
    #  void QMessageBox::setDefaultButton(StandardButton button)
    one.setDefaultButton(QMessageBox.StandardButton.Ok)
    other.setDefaultButton(QMessageBox.StandardButton.ButtonMask)

  def test_set_escape_button(self) -> None:
    """What 'setEscapeButton' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setEscapeButton(QAbstractButton *button)
    button = QPushButton('Hello World')
    one.setEscapeButton(button)
    button2 = QPushButton('a')
    other.setEscapeButton(button2)
    #  void QMessageBox::setEscapeButton(StandardButton button)
    one.setEscapeButton(QMessageBox.StandardButton.Ok)
    other.setEscapeButton(QMessageBox.StandardButton.ButtonMask)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setIcon(Icon a0)
    one.setIcon(QMessageBox.Icon.Information)
    self.assertAnswer(one.icon(), QMessageBox.Icon.Information)
    other.setIcon(QMessageBox.Icon.Question)
    self.assertAnswer(other.icon(), QMessageBox.Icon.Question)

  def test_set_icon_pixmap(self) -> None:
    """What 'setIconPixmap' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setIconPixmap(const QPixmap &pixmap)
    one.setIconPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.setIconPixmap(
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_set_text_format(self) -> None:
    """What 'setTextFormat' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setTextFormat(Qt::TextFormat format)
    one.setTextFormat(Qt.TextFormat.RichText)
    self.assertAnswer(one.textFormat(), Qt.TextFormat.RichText)
    other.setTextFormat(Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.textFormat(), Qt.TextFormat.MarkdownText)

  def test_set_text_interaction_flags(self) -> None:
    """What 'setTextInteractionFlags' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setTextInteractionFlags(Qt::TextInteractionFlags
    #      flags)
    one.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextSelectableByMouse)
    self.assertAnswer(
        one.textInteractionFlags(),
        Qt.TextInteractionFlags.TextSelectableByMouse)
    other.setTextInteractionFlags(
        Qt.TextInteractionFlags.TextBrowserInteraction)
    self.assertAnswer(
        other.textInteractionFlags(),
        Qt.TextInteractionFlags.TextBrowserInteraction)

  def test_set_check_box(self) -> None:
    """What 'setCheckBox' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setCheckBox(QCheckBox *cb)
    cb = QCheckBox()
    one.setCheckBox(cb)
    self.assertEqual(len(one.children()), 5)
    cb2 = QCheckBox()
    other.setCheckBox(cb2)
    self.assertEqual(len(other.children()), 5)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setOption(Option option, bool on)
    one.setOption(QMessageBox.Option.DontUseNativeDialog, True)
    self.assertAnswer(one.options(), QMessageBox.Options.DontUseNativeDialog)
    other.setOption(QMessageBox.Option.DontUseNativeDialog, False)
    one.setOption(QMessageBox.Option.DontUseNativeDialog)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setOptions(Options options)
    one.setOptions(QMessageBox.Options.DontUseNativeDialog)
    self.assertAnswer(one.options(), QMessageBox.Options.DontUseNativeDialog)
    other.setOptions(QMessageBox.Options.DontUseNativeDialog)
    self.assertAnswer(
        other.options(), QMessageBox.Options.DontUseNativeDialog)

  def test_set_button_text(self) -> None:
    """What 'setButtonText' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setButtonText(int button, const QString &text)
    one.setButtonText(2, 'Hello World')
    other.setButtonText(3, 'abcdefgh')

  def test_set_informative_text(self) -> None:
    """What 'setInformativeText' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setInformativeText(const QString &text)
    one.setInformativeText('Hello World')
    self.assertAnswer(one.informativeText(), 'Hello World')
    self.assertAnswer(one.hasHeightForWidth(), True)
    self.assertEqual(len(one.children()), 5)
    other.setInformativeText('abcdefgh')
    self.assertAnswer(other.informativeText(), 'abcdefgh')
    self.assertAnswer(other.hasHeightForWidth(), True)
    self.assertEqual(len(other.children()), 5)

  def test_set_detailed_text(self) -> None:
    """What 'setDetailedText' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setDetailedText(const QString &text)
    one.setDetailedText('Hello World')
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(one.detailedText(), 'Hello World')
    self.assertEqual(len(one.children()), 5)
    other.setDetailedText('abcdefgh')
    self.assertEqual(len(other.buttons()), 1)
    self.assertAnswer(other.detailedText(), 'abcdefgh')
    self.assertEqual(len(other.children()), 5)

  def test_set_window_title(self) -> None:
    """What 'setWindowTitle' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setWindowTitle(const QString &title)
    one.setWindowTitle('Hello World')
    self.assertAnswer(one.windowTitle(), 'Hello World')
    other.setWindowTitle('abcdefgh')
    self.assertAnswer(other.windowTitle(), 'abcdefgh')

  def test_set_window_modality(self) -> None:
    """What 'setWindowModality' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::setWindowModality(Qt::WindowModality windowModality)
    one.setWindowModality(Qt.WindowModality.WindowModal)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags(134230019))
    other.setWindowModality(Qt.WindowModality.ApplicationModal)
    self.assertAnswer(other.windowFlags(), Qt.WindowFlags(134230019))

  def test_made(self) -> None:
    """What a new QMessageBox answers."""
    #  QMessageBox::QMessageBox(QWidget *parent)
    parent = QWidget()
    made = QMessageBox(parent)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QMessageBox(parent2)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QMessageBox()
    #  QMessageBox::QMessageBox(Icon icon, const QString &title, const
    #      QString &text, StandardButtons buttons, QWidget *parent,
    #      Qt::WindowFlags flags)
    parent3 = QWidget()
    made = QMessageBox(
        QMessageBox.Icon.Information,
        'Hello World',
        'abcdefgh',
        QMessageBox.StandardButtons.Ok,
        parent3,
        Qt.WindowFlags.Window)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(made.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.MSWindowsFixedSizeDialogHint |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowCloseButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent4 = QWidget()
    made = QMessageBox(
        QMessageBox.Icon.Question,
        'abcdefgh',
        'x=1; y=2',
        QMessageBox.StandardButtons.ButtonMask,
        parent4,
        Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertEqual(len(made.buttons()), 18)
    self.assertAnswer(
        made.standardButtons(),
        QMessageBox.StandardButtons.Ok |
        QMessageBox.StandardButtons.Save |
        QMessageBox.StandardButtons.SaveAll |
        QMessageBox.StandardButtons.Open |
        QMessageBox.StandardButtons.Yes |
        QMessageBox.StandardButtons.YesToAll |
        QMessageBox.StandardButtons.No |
        QMessageBox.StandardButtons.NoToAll |
        QMessageBox.StandardButtons.Abort |
        QMessageBox.StandardButtons.Retry |
        QMessageBox.StandardButtons.Ignore |
        QMessageBox.StandardButtons.Close |
        QMessageBox.StandardButtons.Cancel |
        QMessageBox.StandardButtons.Discard |
        QMessageBox.StandardButtons.Help |
        QMessageBox.StandardButtons.Apply |
        QMessageBox.StandardButtons.Reset |
        QMessageBox.StandardButtons.RestoreDefaults)
    self.assertAnswer(made.text(), 'x=1; y=2')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Question)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'abcdefgh')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253373))
    made = QMessageBox(
        QMessageBox.Icon.Information, 'Hello World', 'abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.windowTitle(), 'Hello World')
    made = QMessageBox(
        QMessageBox.Icon.Information,
        'Hello World',
        'abcdefgh',
        QMessageBox.StandardButtons.Ok)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(made.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.windowTitle(), 'Hello World')
    parent5 = QWidget()
    made = QMessageBox(
        QMessageBox.Icon.Information,
        'Hello World',
        'abcdefgh',
        QMessageBox.StandardButtons.Ok,
        parent5)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(made.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    #  QMessageBox::QMessageBox(const QString &title, const QString &text,
    #      Icon icon, int button0, int button1, int button2, QWidget *parent,
    #      Qt::WindowFlags f)
    parent6 = QWidget()
    made = QMessageBox(
        'Hello World',
        'abcdefgh',
        QMessageBox.Icon.Information,
        2,
        3,
        5,
        parent6,
        Qt.WindowFlags.Window)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowCloseButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent7 = QWidget()
    made = QMessageBox(
        'abcdefgh',
        'x=1; y=2',
        QMessageBox.Icon.Question,
        3,
        5,
        7,
        parent7,
        Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.text(), 'x=1; y=2')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Question)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'abcdefgh')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253629))
    made = QMessageBox(
        'Hello World', 'abcdefgh', QMessageBox.Icon.Information, 2, 3, 5)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.windowTitle(), 'Hello World')
    parent8 = QWidget()
    made = QMessageBox(
        'Hello World',
        'abcdefgh',
        QMessageBox.Icon.Information,
        2,
        3,
        5,
        parent8)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.icon(), QMessageBox.Icon.Information)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))

  def test_add_button(self) -> None:
    """What 'addButton' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::addButton(QAbstractButton *button, ButtonRole role)
    button = QPushButton('Hello World')
    one.addButton(button, QMessageBox.ButtonRole.InvalidRole)
    button2 = QPushButton('a')
    other.addButton(button2, QMessageBox.ButtonRole.ApplyRole)
    self.assertEqual(len(other.buttons()), 1)
    #  QPushButton *QMessageBox::addButton(const QString &text, ButtonRole
    #      role)
    self.assertIs(
        type(
            one.addButton(
                'Hello World', QMessageBox.ButtonRole.InvalidRole)),
        QPushButton)
    self.assertIs(
        type(other.addButton('abcdefgh', QMessageBox.ButtonRole.ApplyRole)),
        QPushButton)
    self.assertEqual(len(other.buttons()), 2)
    #  QPushButton *QMessageBox::addButton(StandardButton button)
    self.assertIs(
        type(one.addButton(QMessageBox.StandardButton.Ok)), QPushButton)
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(one.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertIs(
        type(other.addButton(QMessageBox.StandardButton.ButtonMask)),
        QPushButton)
    self.assertAnswer(
        other.standardButtons(), QMessageBox.StandardButtons.ButtonMask)

  def test_remove_button(self) -> None:
    """What 'removeButton' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::removeButton(QAbstractButton *button)
    button = QPushButton('Hello World')
    one.removeButton(button)
    button2 = QPushButton('a')
    other.removeButton(button2)

  def test_open(self) -> None:
    """What 'open' answers."""
    one, other = self.one, self.other
    #  void QDialog::open()
    one.open()
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(one.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.open()
    self.assertEqual(len(other.buttons()), 1)
    self.assertAnswer(
        other.standardButtons(), QMessageBox.StandardButtons.Ok)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.WindowModal)
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)

  def test_button_clicked(self) -> None:
    """What 'buttonClicked' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::buttonClicked(QAbstractButton *button)
    button = QPushButton('Hello World')
    self.assertEmits(one.buttonClicked, (button,), (button,))
    button2 = QPushButton('a')
    self.assertEmits(other.buttonClicked, (button2,), (button2,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QMessageBox::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    event = QCloseEvent()
    other.closeEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QMessageBox::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

class TestQMessageBoxOfQt(TestQMessageBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
