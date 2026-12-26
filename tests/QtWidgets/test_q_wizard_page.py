"""
TestQWizardPage asks each function of QWizardPage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize, QVariant, Qt
from cutienator.QtGui import QImage, QPixmap
from cutienator.QtWidgets import QApplication, QWidget, QWizard, QWizardPage

from tests.charon_test import CharonTest


class TestQWizardPage(CharonTest):
  """The functions of QWizardPage."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWizardPage()
    self.other = QWizardPage()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWizardPage::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWizardPage.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWizardPage.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWizardPage.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWizardPage.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWizardPage::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QWizardPage::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_sub_title(self) -> None:
    """What 'subTitle' answers."""
    one, other = self.one, self.other
    #  QString QWizardPage::subTitle() const
    self.assertAnswer(one.subTitle(), '')
    self.assertAnswer(other.subTitle(), '')

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QWizardPage::pixmap(QWizard::WizardPixmap which) const
    given = one.pixmap(QWizard.WizardPixmap.LogoPixmap)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(QWizard.WizardPixmap.BackgroundPixmap)
    self.assertIs(type(given), QPixmap)

  def test_is_final_page(self) -> None:
    """What 'isFinalPage' answers."""
    one, other = self.one, self.other
    #  bool QWizardPage::isFinalPage() const
    self.assertAnswer(one.isFinalPage(), True)
    self.assertAnswer(other.isFinalPage(), True)

  def test_is_commit_page(self) -> None:
    """What 'isCommitPage' answers."""
    one, other = self.one, self.other
    #  bool QWizardPage::isCommitPage() const
    self.assertAnswer(one.isCommitPage(), False)
    self.assertAnswer(other.isCommitPage(), False)

  def test_button_text(self) -> None:
    """What 'buttonText' answers."""
    one, other = self.one, self.other
    #  QString QWizardPage::buttonText(QWizard::WizardButton which) const
    self.assertAnswer(one.buttonText(QWizard.WizardButton.NextButton), '')
    self.assertAnswer(other.buttonText(QWizard.WizardButton.NoButton), '')

  def test_is_complete(self) -> None:
    """What 'isComplete' answers."""
    one, other = self.one, self.other
    #  bool QWizardPage::isComplete() const
    self.assertAnswer(one.isComplete(), True)
    self.assertAnswer(other.isComplete(), True)

  def test_next_id(self) -> None:
    """What 'nextId' answers."""
    one, other = self.one, self.other
    #  int QWizardPage::nextId() const
    self.assertAnswer(one.nextId(), -1)
    self.assertAnswer(other.nextId(), -1)

  def test_field(self) -> None:
    """What 'field' answers."""
    one, other = self.one, self.other
    #  QVariant QWizardPage::field(const QString &name) const
    self.assertAnswer(one.field('Hello World'), QVariant())
    self.assertAnswer(other.field('abcdefgh'), QVariant())

  def test_wizard(self) -> None:
    """What 'wizard' answers."""
    one, other = self.one, self.other
    #  QWizard *QWizardPage::wizard() const
    self.assertIsNone(one.wizard())
    self.assertIsNone(other.wizard())

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_sub_title(self) -> None:
    """What 'setSubTitle' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setSubTitle(const QString &subTitle)
    one.setSubTitle('Hello World')
    self.assertAnswer(one.subTitle(), 'Hello World')
    other.setSubTitle('abcdefgh')
    self.assertAnswer(other.subTitle(), 'abcdefgh')

  def test_set_pixmap(self) -> None:
    """What 'setPixmap' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setPixmap(QWizard::WizardPixmap which, const QPixmap
    #      &pixmap)
    one.setPixmap(
        QWizard.WizardPixmap.LogoPixmap,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.setPixmap(
        QWizard.WizardPixmap.BackgroundPixmap,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_set_final_page(self) -> None:
    """What 'setFinalPage' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setFinalPage(bool finalPage)
    one.setFinalPage(True)
    other.setFinalPage(False)

  def test_set_commit_page(self) -> None:
    """What 'setCommitPage' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setCommitPage(bool commitPage)
    one.setCommitPage(True)
    self.assertAnswer(one.isCommitPage(), True)
    other.setCommitPage(False)

  def test_set_button_text(self) -> None:
    """What 'setButtonText' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setButtonText(QWizard::WizardButton which, const
    #      QString &text)
    one.setButtonText(QWizard.WizardButton.NextButton, 'Hello World')
    other.setButtonText(QWizard.WizardButton.NoButton, 'abcdefgh')

  def test_set_field(self) -> None:
    """What 'setField' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::setField(const QString &name, const QVariant &value)
    one.setField('Hello World', QVariant(5))
    other.setField('abcdefgh', QVariant('12'))

  def test_made(self) -> None:
    """What a new QWizardPage answers."""
    #  QWizardPage::QWizardPage(QWidget *parent)
    parent = QWidget()
    made = QWizardPage(parent)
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
    made = QWizardPage(parent2)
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
    made = QWizardPage()

  def test_initialize_page(self) -> None:
    """What 'initializePage' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::initializePage()
    one.initializePage()
    other.initializePage()

  def test_cleanup_page(self) -> None:
    """What 'cleanupPage' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::cleanupPage()
    one.cleanupPage()
    other.cleanupPage()

  def test_validate_page(self) -> None:
    """What 'validatePage' answers."""
    one, other = self.one, self.other
    #  bool QWizardPage::validatePage()
    self.assertAnswer(one.validatePage(), True)
    self.assertAnswer(other.validatePage(), True)

  def test_complete_changed(self) -> None:
    """What 'completeChanged' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::completeChanged()
    self.assertEmits(one.completeChanged, (), ())
    self.assertEmits(other.completeChanged, (), ())

  def test_register_field(self) -> None:
    """What 'registerField' answers."""
    one, other = self.one, self.other
    #  void QWizardPage::registerField(const QString &name, QWidget *widget,
    #      const char *property, const char *changedSignal)
    widget = QWidget()
    one.registerField('Hello World', widget, 'Hello World', 'abcdefgh')
    widget2 = QWidget()
    other.registerField('abcdefgh', widget2, 'abcdefgh', 'x=1; y=2')
    widget3 = QWidget()
    one.registerField('Hello World', widget3)
    widget4 = QWidget()
    one.registerField('Hello World', widget4, 'Hello World')

class TestQWizardPageOfQt(TestQWizardPage):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
