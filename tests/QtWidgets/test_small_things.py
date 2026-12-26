"""
TestSmallThings is what is left of the widgets: the application as a whole,
hints and pictures at the start, what is drawn in a text and printed of it,
the versions of the options of a style. By hand: each changes what the whole
program shares, or gives what Charon has no words for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator import QtWidgets
from cutienator.QtCore import QByteArray, QDataStream, QDate, QEvent
from cutienator.QtCore import QIODevice, QPoint, QPointF, QRect, Qt, QTimer
from cutienator.QtGui import QAccessible, QColor, QFont, QIcon, QImage
from cutienator.QtGui import QMatrix4x4, QMouseEvent, QPainter, QPalette
from cutienator.QtGui import QPdfWriter, QPixmap, QTextCharFormat
from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QAccessibleWidget, QAccessibleWidgetV2
from cutienator.QtWidgets import QApplication, QCalendarWidget, QColormap
from cutienator.QtWidgets import QComboBox, QFontComboBox, QGraphicsRotation
from cutienator.QtWidgets import QLabel, QMenu
from cutienator.QtWidgets import QPlainTextDocumentLayout, QPlainTextEdit
from cutienator.QtWidgets import QPushButton, QSizePolicy, QSplashScreen
from cutienator.QtWidgets import QStyledItemDelegate, QSystemTrayIcon
from cutienator.QtWidgets import QTextEdit, QToolTip, QTreeWidgetItem
from cutienator.QtWidgets import QWidget

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

OPTIONS = (
    'Button', 'ComboBox', 'DockWidget', 'FocusRect', 'Frame',
    'GraphicsItem', 'GroupBox', 'Header', 'HeaderV2', 'MenuItem',
    'MenuItemV2', 'ProgressBar', 'RubberBand', 'SizeGrip', 'Slider',
    'SpinBox', 'Tab', 'TabBarBase', 'TabWidgetFrame', 'TitleBar', 'ToolBar',
    'ToolBox', 'ToolButton', 'ViewItem')


class Splash(QSplashScreen):
  """A picture at the start that notes what Qt has it do."""

  taken = []  # type: List[str]

  def drawContents(self, painter: QPainter) -> None:
    """Draws over what Qt draws."""
    self.taken.append('drawContents')
    super().drawContents(painter)
    painter.fillRect(0, 0, 9, 9, QColor('red'))

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Notes it, and hands it on."""
    self.taken.append('mousePressEvent')
    super().mousePressEvent(event)

  def event(self, event: QEvent) -> bool:
    """Notes it, and hands it on."""
    self.taken.append('event')
    return super().event(event)


class TestSmallThings(InFolder, KeptTest):
  """QApplication, QSplashScreen, QToolTip, QSystemTrayIcon, the texts and
  the options of the styles."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_versions(self) -> None:
    """An option of a style says which version it is."""
    for name in OPTIONS:
      with self.subTest(name=name):
        kind = getattr(QtWidgets, 'QStyleOption%s' % name)
        plain = kind()
        for version in (1, 7):
          one = kind(version)
          self.assertEqual(one.version, version)
          self.assertEqual(one.type, plain.type)

  def test_application(self) -> None:
    """Windows at a place, who has the keys, and an event for all."""
    app, moved = self.app, []
    window = QWidget()
    one, two = QPushButton('one', window), QPushButton('two', window)
    two.move(0, 40)
    window.setGeometry(50, 60, 200, 100)
    window.show()
    self.until(window.isVisible)
    place = window.mapToGlobal(QPoint(150, 80))
    self.assertIs(app.topLevelAt(place.x(), place.y()), window)
    self.assertIsNone(app.topLevelAt(-5000, -5000))
    app.focusChanged.connect(lambda *both: moved.append(both))
    app.focusChanged.emit(one, two)
    self.assertEqual(moved, [(one, two)])
    self.assertIsNone(app.resolveInterface('QNoSuchThing', 1))
    if app.platformName() == 'xcb':
      self.assertTrue(app.resolveInterface('QX11Application', 1))
    self.assertIsNone(app.beep())
    #  The application hands a new language on to each window.
    heard = []

    class Heard(QWidget):
      """Notes that it was told."""

      def changeEvent(self, event: QEvent) -> None:
        """Notes it."""
        heard.append(event.type())
        super().changeEvent(event)

    other = Heard()
    other.ensurePolished()
    del heard[:]
    app.event(QEvent(QEvent.Type.LanguageChange))
    self.until(lambda: QEvent.Type.LanguageChange in heard)

  def test_at_the_start(self) -> None:
    """A picture that a program draws on, and that a press hides."""
    picture = QPixmap(60, 40)
    picture.fill(QColor(1, 2, 3))
    screen = self.app.primaryScreen()
    one = Splash(screen, picture)
    self.assertIs(one.screen(), screen)
    self.assertEqual(one.pixmap().toImage().pixelColor(5, 5),
                     QColor(1, 2, 3))
    self.assertTrue(one.geometry().center().x() - screen.geometry().center(
        ).x() in range(-2, 3))
    one.show()
    del one.taken[:]
    one.repaint()
    #  A screen shows it a moment later, and it is drawn then.
    self.until(lambda: 'drawContents' in one.taken)
    self.assertIn('event', one.taken)
    look = one.grab().toImage()
    self.assertEqual(look.pixelColor(4, 4), QColor('red'))
    self.assertEqual(look.pixelColor(30, 20), QColor(1, 2, 3))
    #  What it is to say Qt writes over the picture.
    one.showMessage('hay', Qt.AlignmentFlag.AlignCenter.value,
                    QColor('white'))
    self.assertFalse(one.grab().toImage() == look)
    one.clearMessage()
    self.assertTrue(one.grab().toImage() == look)
    at, left = QPointF(5.0, 5.0), Qt.MouseButton.LeftButton
    self.app.sendEvent(one, QMouseEvent(
        QEvent.Type.MouseButtonPress, at, at, left, left,
        Qt.KeyboardModifier.NoModifier))
    self.assertIn('mousePressEvent', one.taken)
    self.assertFalse(one.isVisible())

  def test_hints(self) -> None:
    """The colours and the font of the hints, for the whole program."""
    colours, font = QPalette(QToolTip.palette()), QFont(QToolTip.font())
    self.addCleanup(QToolTip.setPalette, QPalette(colours))
    self.addCleanup(QToolTip.setFont, QFont(font))
    role = QPalette.ColorRole.ToolTipText
    for color, size in (('red', 19), ('blue', 23)):
      colours.setColor(role, QColor(color))
      font.setPointSize(size)
      QToolTip.setPalette(colours)
      QToolTip.setFont(font)
      self.assertEqual(QToolTip.palette().color(role), QColor(color))
      self.assertEqual(QToolTip.font().pointSize(), size)

  def test_in_the_tray(self) -> None:
    """Shown and hidden, with an event of its own; what it says goes to the
    desktop, where there is one."""
    picture, told = QPixmap(16, 16), []
    picture.fill(QColor('red'))

    class Own(QSystemTrayIcon):
      """Notes its events."""

      def event(self, event: QEvent) -> bool:
        """Notes it, and hands it on."""
        told.append(event.type())
        return super().event(event)

    one = Own(QIcon(picture))
    self.assertIsInstance(QSystemTrayIcon.supportsMessages(), bool)
    self.assertFalse(one.isVisible())
    self.assertEqual(one.geometry(), QRect())
    for show, wanted in ((one.show, True), (one.hide, False),
                         (lambda: one.setVisible(True), True),
                         (lambda: one.setVisible(False), False)):
      show()
      self.assertEqual(one.isVisible(), wanted)
    #  An event of a program is taken, one that means nothing here is not.
    self.assertTrue(self.app.sendEvent(one, QEvent(QEvent.Type.User)))
    self.assertFalse(self.app.sendEvent(one, QEvent(QEvent.Type.Style)))
    self.assertIn(QEvent.Type.User, told)
    if self.app.platformName() == 'offscreen' and (
        sys.platform.startswith('linux')):
      #  X11 without a desktop has balloons of Qt's own.
      self.assertTrue(QSystemTrayIcon.supportsMessages())
    #  Without a tray nothing can be seen of these two.
    one.showMessage('hay', 'needle', QSystemTrayIcon.MessageIcon.Warning, 9)
    one.showMessage('hay', 'needle', QIcon(picture), 9)

  def test_marked_in_a_text(self) -> None:
    """Parts of a text are marked, and it is printed."""
    for kind in (QTextEdit, QPlainTextEdit):
      with self.subTest(kind=kind.__name__):
        one = kind('hay needle straw')
        one.resize(300, 80)
        plain = one.grab().toImage()
        mark, form = QTextEdit.ExtraSelection(), QTextCharFormat()
        form.setBackground(QColor('red'))
        cursor = QTextCursor(one.document())
        cursor.setPosition(4)
        cursor.setPosition(10, QTextCursor.MoveMode.KeepAnchor)
        mark.cursor, mark.format = cursor, form
        copy = QTextEdit.ExtraSelection(mark)
        one.setExtraSelections([copy])
        given = one.extraSelections()
        self.assertEqual([each.cursor.selectedText() for each in given],
                         ['needle'])
        self.assertEqual(
            given[0].format.background().color(), QColor('red'))
        self.assertFalse(one.grab().toImage() == plain)
        one.setExtraSelections([])
        self.assertTrue(one.grab().toImage() == plain)
        name = '%s.pdf' % kind.__name__
        writer = QPdfWriter(name)
        one.print(writer)
        del writer
        self.assertTrue(self.read(name).startswith(b'%PDF-'))
        self.assertIn(b'/Page', self.read(name))
    one, heard = QTextEdit(), []
    one.currentCharFormatChanged.connect(
        lambda form: heard.append(form.fontItalic()))
    one.setFontItalic(True)
    self.assertEqual(heard[-1:], [True])
    one.setFontItalic(False)
    self.assertEqual(heard[-1:], [False])
    form = QTextCharFormat()
    form.setFontItalic(True)
    one.currentCharFormatChanged.emit(form)
    self.assertEqual(heard[-1:], [True])

  def test_plain_text(self) -> None:
    """Where the mark stands, and what a text is painted with."""
    seen = []

    class Own(QPlainTextEdit):
      """Asks as it is painted."""

      def ask(self) -> Any:
        """What it is painted with."""
        return self.getPaintContext()

    class Lines(QPlainTextDocumentLayout):
      """Notes that it is to draw."""

      def draw(self, painter: QPainter, context: Any) -> None:
        """Notes it, and hands it on."""
        seen.append(context.cursorPosition)
        super().draw(painter, context)

    one = Own('hay needle')
    one.show()
    first = one.cursorRect()
    self.assertEqual(first, one.cursorRect(one.textCursor()))
    one.moveCursor(QTextCursor.MoveOperation.End)
    self.assertGreater(one.cursorRect().x(), first.x())
    self.assertEqual(one.cursorRect().y(), first.y())
    colours = QPalette(one.palette())
    colours.setColor(QPalette.ColorRole.Text, QColor('red'))
    one.setPalette(colours)
    self.assertEqual(one.ask().palette.color(
        QPalette.ColorRole.Text), QColor('red'))
    text = one.document()
    text.setDocumentLayout(Lines(text))
    out = QImage(9, 9, QImage.Format.Format_RGB32)
    painter = QPainter(out)
    text.drawContents(painter)
    painter.end()
    self.assertEqual(len(seen), 1)

  def test_colours_there_are(self) -> None:
    """As many as the screen has, also after Qt has begun anew."""
    depth = self.app.primaryScreen().depth()
    before = QColormap.instance()
    self.assertEqual(before.depth(), depth)
    QColormap.cleanup()
    QColormap.initialize()
    self.assertEqual(QColormap.instance().depth(), depth)

  def test_values(self) -> None:
    """What a calendar, a box, an item and a policy give."""
    calendar, form, day = QCalendarWidget(), QTextCharFormat(), (
        QDate(2024, 2, 29))
    form.setFontItalic(True)
    calendar.setDateTextFormat(day, form)
    given = calendar.dateTextFormat()
    self.assertEqual([*given], [day])
    self.assertTrue(given[day].fontItalic())
    box, delegate = QComboBox(), QStyledItemDelegate()
    self.assertIsNotNone(box.itemDelegate())
    box.setItemDelegate(delegate)
    self.assertIs(box.itemDelegate(), delegate)
    fonts, font = QFontComboBox(), QFont('Serif', 27)
    #  Of one that was not set Qt gives a font as any other, in C++ too.
    self.assertEqual(fonts.displayFont('Serif'), QFont())
    fonts.setDisplayFont('Serif', font)
    self.assertEqual(fonts.displayFont('Serif').pointSize(), 27)
    item = QTreeWidgetItem()
    item.setFont(1, font)
    self.assertEqual(item.font(1).pointSize(), 27)
    self.assertNotEqual(item.font(0).pointSize(), 27)
    policy, kept = QSizePolicy(QSizePolicy.Policy.Expanding,
                               QSizePolicy.Policy.Fixed), QByteArray()
    policy.setHorizontalStretch(3)
    stream = QDataStream(kept, QIODevice.OpenModeFlag.WriteOnly)
    stream << policy
    other = QSizePolicy()
    QDataStream(kept) >> other
    self.assertEqual(other, policy)
    self.assertEqual(other.horizontalStretch(), 3)

  def test_for_those_who_cannot_see(self) -> None:
    """What a widget with others in it tells."""
    window = QWidget()
    parts = [QLabel(word, window) for word in ('hay', 'needle')]
    window.show()
    one = QAccessible.queryAccessibleInterface(window)
    for at in range(2):
      child = QAccessible.queryAccessibleInterface(parts[at])
      self.assertEqual(one.indexOfChild(child), at)
    self.assertFalse(one.state().disabled)
    window.setEnabled(False)
    self.assertTrue(one.state().disabled)
    for kind in (QAccessibleWidget, QAccessibleWidgetV2):
      own = kind(window, QAccessible.Role.Grouping, 'needle')
      self.assertEqual(own.text(QAccessible.Text.Name), 'needle')

  def test_turned(self) -> None:
    """A turn of an item, written into a matrix."""
    one, matrix = QGraphicsRotation(), QMatrix4x4()
    one.setAngle(90.0)
    one.applyTo(matrix)
    place = matrix.map(QPointF(10.0, 0.0))
    self.assertAlmostEqual(place.x(), 0.0, places=4)
    self.assertAlmostEqual(place.y(), 10.0, places=4)

  def test_an_empty_menu(self) -> None:
    """A menu of nothing is left at once."""
    menu = QMenu()
    QTimer.singleShot(0, menu.close)
    self.assertIsNone(menu.exec(QPoint(5, 5)))
