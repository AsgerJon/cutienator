"""
TestQWizard asks each function of QWizard what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QList, QRect, QSize
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QImage, QPaintEvent, QPixmap, QRegion
from cutienator.QtGui import QResizeEvent
from cutienator.QtWidgets import QApplication, QPushButton, QWidget, QWizard
from cutienator.QtWidgets import QWizardPage

from tests.charon_test import CharonTest


class TestQWizard(CharonTest):
  """The functions of QWizard."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWizard()
    self.other = QWizard()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWizard::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWizard.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWizard.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWizard.tr('Hello World'), 'Hello World')
    self.assertAnswer(QWizard.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWizard::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_page(self) -> None:
    """What 'page' answers."""
    one, other = self.one, self.other
    #  QWizardPage *QWizard::page(int id) const
    self.assertIsNone(one.page(2))
    self.assertIsNone(other.page(3))

  def test_has_visited_page(self) -> None:
    """What 'hasVisitedPage' answers."""
    one, other = self.one, self.other
    #  bool QWizard::hasVisitedPage(int id) const
    self.assertAnswer(one.hasVisitedPage(2), False)
    self.assertAnswer(other.hasVisitedPage(3), False)
    self.assertAnswer(one.hasVisitedPage(5), False)
    self.assertAnswer(other.hasVisitedPage(7), False)

  def test_visited_ids(self) -> None:
    """What 'visitedIds' answers."""
    one, other = self.one, self.other
    #  QList<int> QWizard::visitedIds() const
    self.assertAnswer(one.visitedIds(), QList[int]([]))
    self.assertAnswer(other.visitedIds(), QList[int]([]))

  def test_page_ids(self) -> None:
    """What 'pageIds' answers."""
    one, other = self.one, self.other
    #  QList<int> QWizard::pageIds() const
    self.assertAnswer(one.pageIds(), QList[int]([]))
    self.assertAnswer(other.pageIds(), QList[int]([]))

  def test_start_id(self) -> None:
    """What 'startId' answers."""
    one, other = self.one, self.other
    #  int QWizard::startId() const
    self.assertAnswer(one.startId(), -1)
    self.assertAnswer(other.startId(), -1)

  def test_current_page(self) -> None:
    """What 'currentPage' answers."""
    one, other = self.one, self.other
    #  QWizardPage *QWizard::currentPage() const
    self.assertIsNone(one.currentPage())
    self.assertIsNone(other.currentPage())

  def test_current_id(self) -> None:
    """What 'currentId' answers."""
    one, other = self.one, self.other
    #  int QWizard::currentId() const
    self.assertAnswer(one.currentId(), -1)
    self.assertAnswer(other.currentId(), -1)

  def test_next_id(self) -> None:
    """What 'nextId' answers."""
    one, other = self.one, self.other
    #  int QWizard::nextId() const
    self.assertAnswer(one.nextId(), -1)
    self.assertAnswer(other.nextId(), -1)

  def test_field(self) -> None:
    """What 'field' answers."""
    one, other = self.one, self.other
    #  QVariant QWizard::field(const QString &name) const
    self.assertAnswer(one.field('Hello World'), QVariant())
    self.assertAnswer(other.field('abcdefgh'), QVariant())

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QWizard::testOption(WizardOption option) const
    self.assertAnswer(
        one.testOption(QWizard.WizardOption.IndependentPages), False)
    self.assertAnswer(
        other.testOption(QWizard.WizardOption.StretchBanner), False)
    self.assertAnswer(
        one.testOption(QWizard.WizardOption.NoCancelButton), False)
    self.assertAnswer(
        other.testOption(QWizard.WizardOption.DisabledBackButtonOnLastPage),
        False)

  def test_button_text(self) -> None:
    """What 'buttonText' answers."""
    one, other = self.one, self.other
    #  QString QWizard::buttonText(WizardButton which) const
    self.assertAnswer(
        one.buttonText(QWizard.WizardButton.NextButton), '&Next >')
    self.assertAnswer(other.buttonText(QWizard.WizardButton.NoButton), '')

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QWizard::button(WizardButton which) const
    self.assertIs(
        type(one.button(QWizard.WizardButton.NextButton)), QPushButton)
    self.assertIsNone(other.button(QWizard.WizardButton.NoButton))

  def test_title_format(self) -> None:
    """What 'titleFormat' answers."""
    one, other = self.one, self.other
    #  Qt::TextFormat QWizard::titleFormat() const
    self.assertAnswer(one.titleFormat(), Qt.TextFormat.AutoText)
    self.assertAnswer(other.titleFormat(), Qt.TextFormat.AutoText)

  def test_sub_title_format(self) -> None:
    """What 'subTitleFormat' answers."""
    one, other = self.one, self.other
    #  Qt::TextFormat QWizard::subTitleFormat() const
    self.assertAnswer(one.subTitleFormat(), Qt.TextFormat.AutoText)
    self.assertAnswer(other.subTitleFormat(), Qt.TextFormat.AutoText)

  def test_pixmap(self) -> None:
    """What 'pixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QWizard::pixmap(WizardPixmap which) const
    given = one.pixmap(QWizard.WizardPixmap.LogoPixmap)
    self.assertIs(type(given), QPixmap)
    given = other.pixmap(QWizard.WizardPixmap.BackgroundPixmap)
    self.assertIs(type(given), QPixmap)

  def test_side_widget(self) -> None:
    """What 'sideWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWizard::sideWidget() const
    self.assertIsNone(one.sideWidget())
    self.assertIsNone(other.sideWidget())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QWizard::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(500, 360))
    self.assertAnswer(other.sizeHint(), QSize(500, 360))

  def test_set_page(self) -> None:
    """What 'setPage' answers."""
    one, other = self.one, self.other
    #  void QWizard::setPage(int id, QWizardPage *page)
    page = QWizardPage()
    one.setPage(2, page)
    self.assertAnswer(one.pageIds(), QList[int]([2]))
    self.assertAnswer(one.startId(), 2)
    page2 = QWizardPage()
    other.setPage(3, page2)
    self.assertAnswer(other.pageIds(), QList[int]([3]))
    self.assertAnswer(other.startId(), 3)

  def test_set_start_id(self) -> None:
    """What 'setStartId' answers."""
    one, other = self.one, self.other
    #  void QWizard::setStartId(int id)
    one.setStartId(2)
    other.setStartId(3)

  def test_set_field(self) -> None:
    """What 'setField' answers."""
    one, other = self.one, self.other
    #  void QWizard::setField(const QString &name, const QVariant &value)
    one.setField('Hello World', QVariant(5))
    other.setField('abcdefgh', QVariant('12'))

  def test_set_wizard_style(self) -> None:
    """What 'setWizardStyle' answers."""
    one, other = self.one, self.other
    #  void QWizard::setWizardStyle(WizardStyle style)
    one.setWizardStyle(QWizard.WizardStyle.ModernStyle)
    other.setWizardStyle(QWizard.WizardStyle.AeroStyle)
    self.assertAnswer(other.wizardStyle(), QWizard.WizardStyle.AeroStyle)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.maximumHeight(), 524287)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QWizard::setOption(WizardOption option, bool on)
    one.setOption(QWizard.WizardOption.IndependentPages, True)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.setOption(QWizard.WizardOption.StretchBanner, False)
    one.setOption(QWizard.WizardOption.IndependentPages)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QWizard::setOptions(WizardOptions options)
    one.setOptions(QWizard.WizardOptions.IndependentPages)
    self.assertAnswer(one.options(), QWizard.WizardOptions.IndependentPages)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.setOptions(QWizard.WizardOptions.StretchBanner)
    self.assertAnswer(other.options(), QWizard.WizardOptions.StretchBanner)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.maximumHeight(), 524287)

  def test_set_button_text(self) -> None:
    """What 'setButtonText' answers."""
    one, other = self.one, self.other
    #  void QWizard::setButtonText(WizardButton which, const QString &text)
    one.setButtonText(QWizard.WizardButton.NextButton, 'Hello World')
    other.setButtonText(QWizard.WizardButton.NoButton, 'abcdefgh')

  def test_set_button(self) -> None:
    """What 'setButton' answers."""
    one, other = self.one, self.other
    #  void QWizard::setButton(WizardButton which, QAbstractButton *button)
    button = QPushButton('Hello World')
    one.setButton(QWizard.WizardButton.NextButton, button)
    button2 = QPushButton('a')
    other.setButton(QWizard.WizardButton.NoButton, button2)

  def test_set_title_format(self) -> None:
    """What 'setTitleFormat' answers."""
    one, other = self.one, self.other
    #  void QWizard::setTitleFormat(Qt::TextFormat format)
    one.setTitleFormat(Qt.TextFormat.RichText)
    self.assertAnswer(one.titleFormat(), Qt.TextFormat.RichText)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.setTitleFormat(Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.titleFormat(), Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.maximumHeight(), 524287)

  def test_set_sub_title_format(self) -> None:
    """What 'setSubTitleFormat' answers."""
    one, other = self.one, self.other
    #  void QWizard::setSubTitleFormat(Qt::TextFormat format)
    one.setSubTitleFormat(Qt.TextFormat.RichText)
    self.assertAnswer(one.subTitleFormat(), Qt.TextFormat.RichText)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.setSubTitleFormat(Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.subTitleFormat(), Qt.TextFormat.MarkdownText)
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.maximumHeight(), 524287)

  def test_set_pixmap(self) -> None:
    """What 'setPixmap' answers."""
    one, other = self.one, self.other
    #  void QWizard::setPixmap(WizardPixmap which, const QPixmap &pixmap)
    one.setPixmap(
        QWizard.WizardPixmap.LogoPixmap,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.setPixmap(
        QWizard.WizardPixmap.BackgroundPixmap,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_set_side_widget(self) -> None:
    """What 'setSideWidget' answers."""
    one, other = self.one, self.other
    #  void QWizard::setSideWidget(QWidget *widget)
    widget = QWidget()
    one.setSideWidget(widget)
    widget2 = QWidget()
    other.setSideWidget(widget2)

  def test_set_default_property(self) -> None:
    """What 'setDefaultProperty' answers."""
    one, other = self.one, self.other
    #  void QWizard::setDefaultProperty(const char *className, const char
    #      *property, const char *changedSignal)
    one.setDefaultProperty('Hello World', 'abcdefgh', 'x=1; y=2')
    other.setDefaultProperty('abcdefgh', 'x=1; y=2', 'Hello World')

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QWizard::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.height(), 360)
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.setVisible(False)

  def test_set_current_id(self) -> None:
    """What 'setCurrentId' answers."""
    one, other = self.one, self.other
    #  void QWizard::setCurrentId(int id)
    one.setCurrentId(2)
    other.setCurrentId(3)

  def test_made(self) -> None:
    """What a new QWizard answers."""
    #  QWizard::QWizard(QWidget *parent, Qt::WindowFlags flags)
    parent = QWidget()
    made = QWizard(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    parent2 = QWidget()
    made = QWizard(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013253629))
    made = QWizard()
    parent3 = QWidget()
    made = QWizard(parent3)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))

  def test_add_page(self) -> None:
    """What 'addPage' answers."""
    one, other = self.one, self.other
    #  int QWizard::addPage(QWizardPage *page)
    page = QWizardPage()
    self.assertAnswer(one.addPage(page), 0)
    self.assertAnswer(one.pageIds(), QList[int]([0]))
    self.assertAnswer(one.startId(), 0)
    page2 = QWizardPage()
    self.assertAnswer(other.addPage(page2), 0)
    self.assertAnswer(other.pageIds(), QList[int]([0]))
    self.assertAnswer(other.startId(), 0)

  def test_remove_page(self) -> None:
    """What 'removePage' answers."""
    one, other = self.one, self.other
    #  void QWizard::removePage(int id)
    one.removePage(2)
    other.removePage(3)

  def test_validate_current_page(self) -> None:
    """What 'validateCurrentPage' answers."""
    one, other = self.one, self.other
    #  bool QWizard::validateCurrentPage()
    self.assertAnswer(one.validateCurrentPage(), True)
    self.assertAnswer(other.validateCurrentPage(), True)

  def test_current_id_changed(self) -> None:
    """What 'currentIdChanged' answers."""
    one, other = self.one, self.other
    #  void QWizard::currentIdChanged(int id)
    self.assertEmits(one.currentIdChanged, (2,), (2,))
    self.assertEmits(other.currentIdChanged, (3,), (3,))

  def test_help_requested(self) -> None:
    """What 'helpRequested' answers."""
    one, other = self.one, self.other
    #  void QWizard::helpRequested()
    self.assertEmits(one.helpRequested, (), ())
    self.assertEmits(other.helpRequested, (), ())

  def test_custom_button_clicked(self) -> None:
    """What 'customButtonClicked' answers."""
    one, other = self.one, self.other
    #  void QWizard::customButtonClicked(int which)
    self.assertEmits(one.customButtonClicked, (2,), (2,))
    self.assertEmits(other.customButtonClicked, (3,), (3,))

  def test_page_added(self) -> None:
    """What 'pageAdded' answers."""
    one, other = self.one, self.other
    #  void QWizard::pageAdded(int id)
    self.assertEmits(one.pageAdded, (2,), (2,))
    self.assertEmits(other.pageAdded, (3,), (3,))

  def test_page_removed(self) -> None:
    """What 'pageRemoved' answers."""
    one, other = self.one, self.other
    #  void QWizard::pageRemoved(int id)
    self.assertEmits(one.pageRemoved, (2,), (2,))
    self.assertEmits(other.pageRemoved, (3,), (3,))

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  void QWizard::back()
    one.back()
    other.back()

  def test_next(self) -> None:
    """What 'next' answers."""
    one, other = self.one, self.other
    #  void QWizard::next()
    one.next()
    other.next()

  def test_restart(self) -> None:
    """What 'restart' answers."""
    one, other = self.one, self.other
    #  void QWizard::restart()
    one.restart()
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.maximumWidth(), 524287)
    self.assertAnswer(one.maximumHeight(), 524287)
    other.restart()
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumWidth(), 524287)
    self.assertAnswer(other.maximumHeight(), 524287)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QWizard::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QWizard::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 40, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 40, 30)))
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 25, 15))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 25, 15)))

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QWizard::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QWizard::done(int result)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

  def test_initialize_page(self) -> None:
    """What 'initializePage' answers."""
    one, other = self.one, self.other
    #  void QWizard::initializePage(int id)
    one.initializePage(2)
    other.initializePage(3)

  def test_cleanup_page(self) -> None:
    """What 'cleanupPage' answers."""
    one, other = self.one, self.other
    #  void QWizard::cleanupPage(int id)
    one.cleanupPage(2)
    other.cleanupPage(3)

class TestQWizardOfQt(TestQWizard):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
