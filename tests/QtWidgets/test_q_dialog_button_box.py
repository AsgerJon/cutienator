"""
TestQDialogButtonBox asks each function of QDialogButtonBox what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QKeySequence, QRegion
from cutienator.QtWidgets import QApplication, QDialogButtonBox, QPushButton
from cutienator.QtWidgets import QSizePolicy, QWidget

from tests.charon_test import CharonTest


class TestQDialogButtonBox(CharonTest):
  """The functions of QDialogButtonBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDialogButtonBox()
    self.other = QDialogButtonBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDialogButtonBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDialogButtonBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDialogButtonBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDialogButtonBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDialogButtonBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_standard_button_text(self) -> None:
    """What 'standardButtonText' answers."""
    #  QString QDialogButtonBox::standardButtonText(StandardButton button)
    self.assertAnswer(
        QDialogButtonBox.standardButtonText(
            QDialogButtonBox.StandardButton.Ok),
        'OK')
    self.assertAnswer(
        QDialogButtonBox.standardButtonText(
            QDialogButtonBox.StandardButton.RestoreDefaults),
        'Restore Defaults')

  def test_standard_button_shortcut(self) -> None:
    """What 'standardButtonShortcut' answers."""
    #  QKeySequence QDialogButtonBox::standardButtonShortcut(StandardButton
    #      button)
    self.assertAnswer(
        QDialogButtonBox.standardButtonShortcut(
            QDialogButtonBox.StandardButton.Ok),
        QKeySequence())
    self.assertAnswer(
        QDialogButtonBox.standardButtonShortcut(
            QDialogButtonBox.StandardButton.RestoreDefaults),
        QKeySequence())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDialogButtonBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QDialogButtonBox::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractButton *> QDialogButtonBox::buttons() const
    self.assertEqual(len(one.buttons()), 0)
    self.assertEqual(len(other.buttons()), 0)

  def test_button_role(self) -> None:
    """What 'buttonRole' answers."""
    one, other = self.one, self.other
    #  ButtonRole QDialogButtonBox::buttonRole(QAbstractButton *button) const
    button = QPushButton('Hello World')
    self.assertAnswer(
        one.buttonRole(button), QDialogButtonBox.ButtonRole.InvalidRole)
    button2 = QPushButton('a')
    self.assertAnswer(
        other.buttonRole(button2), QDialogButtonBox.ButtonRole.InvalidRole)

  def test_standard_buttons(self) -> None:
    """What 'standardButtons' answers."""
    one, other = self.one, self.other
    #  StandardButtons QDialogButtonBox::standardButtons() const
    self.assertAnswer(
        one.standardButtons(), QDialogButtonBox.StandardButtons.NoButton)
    self.assertAnswer(
        other.standardButtons(), QDialogButtonBox.StandardButtons.NoButton)

  def test_standard_button(self) -> None:
    """What 'standardButton' answers."""
    one, other = self.one, self.other
    #  StandardButton QDialogButtonBox::standardButton(QAbstractButton
    #      *button) const
    button = QPushButton('Hello World')
    self.assertAnswer(
        one.standardButton(button), QDialogButtonBox.StandardButton.NoButton)
    button2 = QPushButton('a')
    self.assertAnswer(
        other.standardButton(button2),
        QDialogButtonBox.StandardButton.NoButton)

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  QPushButton *QDialogButtonBox::button(StandardButton which) const
    self.assertIsNone(one.button(QDialogButtonBox.StandardButton.Ok))
    self.assertIsNone(
        other.button(QDialogButtonBox.StandardButton.RestoreDefaults))

  def test_center_buttons(self) -> None:
    """What 'centerButtons' answers."""
    one, other = self.one, self.other
    #  bool QDialogButtonBox::centerButtons() const
    self.assertAnswer(one.centerButtons(), False)
    self.assertAnswer(other.centerButtons(), False)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(2)))

  def test_set_standard_buttons(self) -> None:
    """What 'setStandardButtons' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::setStandardButtons(StandardButtons buttons)
    one.setStandardButtons(QDialogButtonBox.StandardButtons.Ok)
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(
        one.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 2)
    other.setStandardButtons(
        QDialogButtonBox.StandardButtons.RestoreDefaults)
    self.assertEqual(len(other.buttons()), 1)
    self.assertAnswer(
        other.standardButtons(),
        QDialogButtonBox.StandardButtons.RestoreDefaults)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 2)

  def test_set_center_buttons(self) -> None:
    """What 'setCenterButtons' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::setCenterButtons(bool center)
    one.setCenterButtons(True)
    self.assertAnswer(one.centerButtons(), True)
    other.setCenterButtons(False)

  def test_made(self) -> None:
    """What a new QDialogButtonBox answers."""
    #  QDialogButtonBox::QDialogButtonBox(QWidget *parent)
    parent = QWidget()
    made = QDialogButtonBox(parent)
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
    made = QDialogButtonBox(parent2)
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
    made = QDialogButtonBox()
    #  QDialogButtonBox::QDialogButtonBox(Qt::Orientation orientation,
    #      QWidget *parent)
    parent3 = QWidget()
    made = QDialogButtonBox(Qt.Orientation.Horizontal, parent3)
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
    made = QDialogButtonBox(Qt.Orientation.Vertical, parent4)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)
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
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(2)))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDialogButtonBox(Qt.Orientation.Horizontal)
    #  QDialogButtonBox::QDialogButtonBox(StandardButtons buttons, QWidget
    #      *parent)
    parent5 = QWidget()
    made = QDialogButtonBox(QDialogButtonBox.StandardButtons.Ok, parent5)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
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
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    self.assertEqual(len(made.children()), 2)
    parent6 = QWidget()
    made = QDialogButtonBox(
        QDialogButtonBox.StandardButtons.RestoreDefaults, parent6)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(),
        QDialogButtonBox.StandardButtons.RestoreDefaults)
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
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    self.assertEqual(len(made.children()), 2)
    made = QDialogButtonBox(QDialogButtonBox.StandardButtons.Ok)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(made.children()), 2)
    #  QDialogButtonBox::QDialogButtonBox(StandardButtons buttons,
    #      Qt::Orientation orientation, QWidget *parent)
    parent7 = QWidget()
    made = QDialogButtonBox(
        QDialogButtonBox.StandardButtons.Ok,
        Qt.Orientation.Horizontal,
        parent7)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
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
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    self.assertEqual(len(made.children()), 2)
    parent8 = QWidget()
    made = QDialogButtonBox(
        QDialogButtonBox.StandardButtons.RestoreDefaults,
        Qt.Orientation.Vertical,
        parent8)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(),
        QDialogButtonBox.StandardButtons.RestoreDefaults)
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
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(2)))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    self.assertEqual(len(made.children()), 2)
    made = QDialogButtonBox(
        QDialogButtonBox.StandardButtons.Ok, Qt.Orientation.Horizontal)
    self.assertEqual(len(made.buttons()), 1)
    self.assertAnswer(
        made.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
    self.assertAnswer(made.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(made.children()), 2)

  def test_add_button(self) -> None:
    """What 'addButton' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::addButton(QAbstractButton *button, ButtonRole
    #      role)
    button = QPushButton('Hello World')
    one.addButton(button, QDialogButtonBox.ButtonRole.InvalidRole)
    button2 = QPushButton('a')
    other.addButton(button2, QDialogButtonBox.ButtonRole.ApplyRole)
    self.assertEqual(len(other.buttons()), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)
    #  QPushButton *QDialogButtonBox::addButton(const QString &text,
    #      ButtonRole role)
    self.assertIsNone(
        one.addButton(
            'Hello World', QDialogButtonBox.ButtonRole.InvalidRole))
    self.assertIs(
        type(
            other.addButton(
                'abcdefgh', QDialogButtonBox.ButtonRole.ApplyRole)),
        QPushButton)
    self.assertEqual(len(other.buttons()), 2)
    self.assertEqual(len(other.children()), 3)
    #  QPushButton *QDialogButtonBox::addButton(StandardButton button)
    self.assertIs(
        type(one.addButton(QDialogButtonBox.StandardButton.Ok)), QPushButton)
    self.assertEqual(len(one.buttons()), 1)
    self.assertAnswer(
        one.standardButtons(), QDialogButtonBox.StandardButtons.Ok)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 2)
    self.assertIs(
        type(
            other.addButton(
                QDialogButtonBox.StandardButton.RestoreDefaults)),
        QPushButton)
    self.assertEqual(len(other.buttons()), 3)
    self.assertAnswer(
        other.standardButtons(),
        QDialogButtonBox.StandardButtons.RestoreDefaults)
    self.assertEqual(len(other.children()), 4)

  def test_remove_button(self) -> None:
    """What 'removeButton' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::removeButton(QAbstractButton *button)
    button = QPushButton('Hello World')
    one.removeButton(button)
    button2 = QPushButton('a')
    other.removeButton(button2)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::clear()
    one.clear()
    other.clear()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::clicked(QAbstractButton *button)
    button = QPushButton('Hello World')
    self.assertEmits(one.clicked, (button,), (button,))
    button2 = QPushButton('a')
    self.assertEmits(other.clicked, (button2,), (button2,))

  def test_accepted(self) -> None:
    """What 'accepted' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::accepted()
    self.assertEmits(one.accepted, (), ())
    self.assertEmits(other.accepted, (), ())

  def test_help_requested(self) -> None:
    """What 'helpRequested' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::helpRequested()
    self.assertEmits(one.helpRequested, (), ())
    self.assertEmits(other.helpRequested, (), ())

  def test_rejected(self) -> None:
    """What 'rejected' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::rejected()
    self.assertEmits(one.rejected, (), ())
    self.assertEmits(other.rejected, (), ())

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QDialogButtonBox::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QDialogButtonBox::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

class TestQDialogButtonBoxOfQt(TestQDialogButtonBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
