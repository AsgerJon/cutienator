"""
TestQuestionsAnswered opens the ready-made dialogs of Qt, each of which holds
the program until it is answered: a timer does what a person would, and what
the question gives back has to be that. By hand: to Charon none of them comes
back.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List

from cutienator.QtCore import QEvent, QPoint, QStringList, Qt, QTimer
from cutienator.QtGui import QAction, QColor, QFont, QKeyEvent
from cutienator.QtWidgets import QApplication, QColorDialog, QDialog
from cutienator.QtWidgets import QFontDialog, QInputDialog, QLabel
from cutienator.QtWidgets import QLineEdit, QMenu, QMessageBox
from cutienator.QtWidgets import QProgressDialog, QPushButton, QWhatsThis
from cutienator.QtWidgets import QWidget, QWizard, QWizardPage

from tests.kept_test import KeptTest

BUTTON, ICON = QMessageBox.StandardButton, QMessageBox.Icon
OWN = Qt.ApplicationAttribute.AA_DontUseNativeDialogs
YES, NO, STOP = BUTTON.Yes, BUTTON.No, BUTTON.Cancel


class TestQuestionsAnswered(KeptTest):
  """QMessageBox, QInputDialog, QFontDialog, QColorDialog and QMenu."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application; the dialogs are those of Qt."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.before = cls.app.testAttribute(OWN)
    cls.app.setAttribute(OWN)

  @classmethod
  def tearDownClass(cls) -> None:
    """As it was."""
    cls.app.setAttribute(OWN, cls.before)
    super().tearDownClass()

  def answer(self, act: Callable[[Any], Any], kind: type = QDialog) -> None:
    """Has a timer hand the dialog that is open then to a function."""

    def run() -> None:
      """Finds it, and does it."""
      one = QApplication.activeModalWidget()
      if one is None and kind is QMessageBox:
        #  On macOS what only tells something holds nothing up.
        one = [each for each in QApplication.topLevelWidgets()
               if isinstance(each, kind) and each.isVisible()][-1]
      self.assertIsInstance(one, kind)
      self.seen.append((one.windowTitle(), one.parentWidget()))
      act(one)

    self.seen = []  # type: List[Any]
    QTimer.singleShot(0, run)

  def test_with_buttons_of_qt(self) -> None:
    """Four questions, by the buttons Qt has names for."""

    def press(button: Any) -> Callable:
      """Gives what presses a button, and notes what the box is like."""

      def act(one: QMessageBox) -> None:
        """Presses it."""
        found.append((one.icon(), one.text(), one.standardButtons(),
                      one.defaultButton() is one.button(NO)))
        one.button(button).click()

      return act

    found, parent = [], QWidget()  # type: Any
    for name, icon in (
        ('information', ICON.Information), ('question', ICON.Question),
        ('warning', ICON.Warning), ('critical', ICON.Critical)):
      for wanted in (YES, NO):
        with self.subTest(name=name, wanted=wanted):
          del found[:]
          self.answer(press(wanted), QMessageBox)
          self.assertEqual(getattr(QMessageBox, name)(
              parent, 'Ask', 'hay?', YES | NO, NO), wanted)
          self.assertEqual(self.seen, [('Ask', parent)])
          self.assertEqual(found, [(icon, 'hay?', YES | NO, True)])

  def test_with_numbers_and_words(self) -> None:
    """The two older ways to say which buttons there are."""

    def press(label: str) -> Callable:
      """Gives what presses the button of that name."""

      def act(one: QMessageBox) -> None:
        """Finds it."""
        found.append([one.icon(), sorted(
            each.text().replace('&', '') for each in one.buttons())])
        for each in one.buttons():
          if each.text().replace('&', '') == label:
            each.click()

      return act

    found = []  # type: List[Any]
    for name, icon in (
        ('information', ICON.Information), ('question', ICON.Question),
        ('warning', ICON.Warning), ('critical', ICON.Critical)):
      ask = getattr(QMessageBox, name)
      with self.subTest(name=name):
        for button in (YES, STOP):
          self.answer(lambda one, each=button: one.button(each).click())
          self.assertEqual(ask(
              None, 'Ask', 'hay?', YES.value, NO.value, STOP.value),
              button.value)
        for at, word in enumerate(('one', 'two', 'three')):
          del found[:]
          self.answer(press(word), QMessageBox)
          self.assertEqual(
              ask(None, 'Ask', 'hay?', 'one', 'two', 'three', 0, 2), at)
          self.assertEqual(found, [[icon, ['one', 'three', 'two']]])
        #  The last number is what is taken as a person goes away.
        self.answer(lambda one: self.press(one, Qt.Key.Key_Escape))
        self.assertEqual(
            ask(None, 'Ask', 'hay?', 'one', 'two', 'three', 0, 2), 2)

  def press(self, one: QWidget, key: Qt.Key) -> None:
    """Presses a key, and lets it go."""
    for kind in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
      self.app.sendEvent(one, QKeyEvent(
          kind, key.value, Qt.KeyboardModifier.NoModifier))

  def test_about(self) -> None:
    """What only tells something."""
    texts = []

    def act(one: QMessageBox) -> None:
      """Reads it, and ends it."""
      texts.append(one.text() + one.informativeText())
      one.accept()

    self.answer(act, QMessageBox)
    QMessageBox.about(None, 'About', 'a needle')
    self.until(lambda: texts)
    self.assertEqual(self.seen, [('About', None)])
    self.assertEqual(texts, ['a needle'])
    for ask, title in (
        (lambda: QMessageBox.aboutQt(None, 'Mine'), 'Mine'),
        (QApplication.aboutQt, 'About Qt')):
      del texts[:]
      self.answer(act, QMessageBox)
      ask()
      self.until(lambda: texts)
      self.assertEqual(self.seen[0][0], title)
      self.assertIn('Qt', texts[-1])

  def test_written_in(self) -> None:
    """A question for a line, some lines, one of a few, and numbers."""

    def give(name: str, value: Any) -> Callable:
      """Gives what writes a value and takes it."""

      def act(one: QInputDialog) -> None:
        """Writes it."""
        labels.append(one.labelText())
        getattr(one, name)(value)
        one.accept()

      return act

    labels, few = [], QStringList(['hay', 'straw'])
    for ask, args, name, value, left in (
        (QInputDialog.getText, (QLineEdit.EchoMode.Normal, 'hay'),
         'setTextValue', 'needle', ''),
        (QInputDialog.getMultiLineText, ('hay',),
         'setTextValue', 'one\ntwo', ''),
        (QInputDialog.getItem, (few, 1, False),
         'setTextValue', 'hay', 'straw'),
        (QInputDialog.getInt, (5, 0, 90, 2), 'setIntValue', 44, 5),
        (QInputDialog.getInt, (5, 0, 90, 2), 'setIntValue', 444, 5),
        (QInputDialog.getDouble, (1.5, 0.0, 9.0, 2),
         'setDoubleValue', 2.25, 1.5)):
      with self.subTest(ask=ask.__name__, value=value):
        self.answer(give(name, value), QInputDialog)
        self.assertEqual(ask(None, 'Ask', 'which?', *args),
                         (90 if value == 444 else value, True))
        self.assertEqual(self.seen, [('Ask', None)])
        self.assertEqual(labels[-1], 'which?')
        self.answer(lambda one: one.reject(), QInputDialog)
        self.assertEqual(
            ask(None, 'Ask', 'which?', *args), (left, False))

  def test_which_font(self) -> None:
    """The font that is chosen, or the one it began with."""

    def act(one: QFontDialog) -> None:
      """Chooses a larger one."""
      font = QFont(one.currentFont())
      font.setPointSize(23)
      one.setCurrentFont(font)
      sizes.append(one.currentFont().pointSize())
      one.accept()

    first, sizes = QFont(self.app.font()), []
    first.setPointSize(17)
    self.answer(act, QFontDialog)
    font, isTaken = QFontDialog.getFont(first, None, 'Font')
    self.assertEqual((font.pointSize(), isTaken), (23, True))
    self.assertEqual(sizes, [23])
    self.assertEqual(self.seen, [('Font', None)])
    self.answer(lambda one: one.reject(), QFontDialog)
    font, isTaken = QFontDialog.getFont(first)
    self.assertEqual((font.pointSize(), isTaken), (17, False))
    self.answer(act, QFontDialog)
    font, isTaken = QFontDialog.getFont()
    self.assertEqual((font.pointSize(), isTaken), (23, True))
    one = QFontDialog(first)
    self.assertEqual(one.currentFont().pointSize(), 17)
    self.answer(act, QFontDialog)
    one.exec()
    self.assertEqual(one.selectedFont().pointSize(), 23)

  def test_which_colour(self) -> None:
    """The colour that is chosen, and none; those it offers."""

    def act(one: QColorDialog) -> None:
      """Chooses one."""
      self.assertEqual(one.currentColor(), QColor('red'))
      one.setCurrentColor(QColor(1, 2, 3))
      one.accept()

    self.answer(act, QColorDialog)
    self.assertEqual(
        QColorDialog.getColor(QColor('red'), None, 'Colour'),
        QColor(1, 2, 3))
    self.assertEqual(self.seen, [('Colour', None)])
    self.answer(lambda one: one.reject(), QColorDialog)
    self.assertFalse(QColorDialog.getColor(QColor('red')).isValid())
    #  Qt keeps these for the next program, too: each is set back.
    for ask, tell in (
        (QColorDialog.customColor, QColorDialog.setCustomColor),
        (QColorDialog.standardColor, QColorDialog.setStandardColor)):
      before, beside = ask(3), ask(4)
      self.addCleanup(tell, 3, before)
      tell(3, QColor(7, 8, 9))
      self.assertEqual(ask(3), QColor(7, 8, 9))
      self.assertEqual(ask(4), beside)

  def test_chosen_in_a_menu(self) -> None:
    """A menu of some actions gives the one that is taken, or none."""

    def choose(key: Qt.Key) -> Callable:
      """Gives what goes to the second line and presses a key."""

      def act() -> None:
        """Does it."""
        menu = QApplication.activePopupWidget()
        self.assertEqual([*menu.actions()], actions)
        menu.setActiveAction(actions[1])
        self.press(menu, key)

      return act

    actions, told = [QAction('hay'), QAction('needle')], []
    actions[1].triggered.connect(lambda *_: told.append(1))
    for key, wanted, count in ((Qt.Key.Key_Return, actions[1], 1),
                               (Qt.Key.Key_Escape, None, 1)):
      QTimer.singleShot(0, choose(key))
      self.assertIs(QMenu.exec(actions, QPoint(9, 9)), wanted)
      self.assertEqual(len(told), count)

  def test_dialogs_that_tell(self) -> None:
    """One that says how far it is empties a line as it is stopped; one
    with pages has the buttons it is told."""
    one, word = QProgressDialog('wait', 'stop', 0, 9), QLabel('hay')
    one.open(word, '1clear()')
    self.assertTrue(one.isVisible())
    self.assertEqual(word.text(), 'hay')
    one.findChildren(QPushButton)[0].click()
    self.assertEqual(word.text(), '')
    pages, kind = QWizard(), QWizard.WizardButton
    pages.addPage(QWizardPage())
    pages.addPage(QWizardPage())
    pages.setButtonText(kind.CustomButton1, 'needle')
    pages.setOption(QWizard.WizardOption.HaveCustomButton1)
    pages.setButtonLayout(
        [kind.Stretch, kind.CustomButton1, kind.CancelButton])
    pages.show()
    self.assertEqual(
        [pages.button(each).isVisible() for each in (
            kind.CustomButton1, kind.CancelButton, kind.NextButton)],
        [True, True, False])
    self.assertLess(pages.button(kind.CustomButton1).x(),
                    pages.button(kind.CancelButton).x())
    pages.setButtonLayout([kind.CancelButton, kind.CustomButton1])
    self.app.processEvents()
    self.assertGreater(pages.button(kind.CustomButton1).x(),
                       pages.button(kind.CancelButton).x())
    pages.close()

  def test_what_is_this(self) -> None:
    """A word on a widget lies over the window, until it is hidden."""

    def shown() -> int:
      """Gives how many there are."""
      return [one.metaObject().className() for one in
              QApplication.topLevelWidgets() if one.isVisible()
              ].count('QWhatsThat')

    window = QLabel('window')
    window.show()
    self.assertEqual(shown(), 0)
    QWhatsThis.showText(QPoint(20, 20), 'a needle', window)
    self.until(shown)
    QWhatsThis.hideText()
    self.until(lambda: not shown())
