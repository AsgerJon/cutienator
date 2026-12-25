"""
TestQButtonGroup asks each function of QButtonGroup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication, QButtonGroup, QPushButton

from tests.charon_test import CharonTest


class TestQButtonGroup(CharonTest):
  """The functions of QButtonGroup."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QButtonGroup()
    self.other = QButtonGroup()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QButtonGroup::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QButtonGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QButtonGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QButtonGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QButtonGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QButtonGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_exclusive(self) -> None:
    """What 'exclusive' answers."""
    one, other = self.one, self.other
    #  bool QButtonGroup::exclusive() const
    self.assertAnswer(one.exclusive(), True)
    self.assertAnswer(other.exclusive(), True)

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractButton *> QButtonGroup::buttons() const
    self.assertEqual(len(one.buttons()), 0)
    self.assertEqual(len(other.buttons()), 0)

  def test_checked_button(self) -> None:
    """What 'checkedButton' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QButtonGroup::checkedButton() const
    self.assertIsNone(one.checkedButton())
    self.assertIsNone(other.checkedButton())

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  QAbstractButton *QButtonGroup::button(int id) const
    self.assertIsNone(one.button(2))
    self.assertIsNone(other.button(3))

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  int QButtonGroup::id(QAbstractButton *button) const
    button = QPushButton('Hello World')
    self.assertAnswer(one.id(button), -1)
    button2 = QPushButton('a')
    self.assertAnswer(other.id(button2), -1)

  def test_checked_id(self) -> None:
    """What 'checkedId' answers."""
    one, other = self.one, self.other
    #  int QButtonGroup::checkedId() const
    self.assertAnswer(one.checkedId(), -1)
    self.assertAnswer(other.checkedId(), -1)

  def test_set_exclusive(self) -> None:
    """What 'setExclusive' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::setExclusive(bool a0)
    one.setExclusive(True)
    other.setExclusive(False)
    self.assertAnswer(other.exclusive(), False)

  def test_set_id(self) -> None:
    """What 'setId' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::setId(QAbstractButton *button, int id)
    button = QPushButton('Hello World')
    one.setId(button, 2)
    button2 = QPushButton('a')
    other.setId(button2, 3)

  def test_made(self) -> None:
    """What a new QButtonGroup answers."""
    #  QButtonGroup::QButtonGroup(QObject *parent)
    parent = QObject()
    made = QButtonGroup(parent)
    parent2 = QObject()
    made = QButtonGroup(parent2)
    made = QButtonGroup()

  def test_add_button(self) -> None:
    """What 'addButton' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::addButton(QAbstractButton *a0, int id)
    a0 = QPushButton('Hello World')
    one.addButton(a0, 2)
    self.assertEqual(len(one.buttons()), 1)
    a02 = QPushButton('a')
    other.addButton(a02, 3)
    self.assertEqual(len(other.buttons()), 1)
    a03 = QPushButton('Hello World')
    one.addButton(a03)
    self.assertEqual(len(one.buttons()), 2)

  def test_remove_button(self) -> None:
    """What 'removeButton' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::removeButton(QAbstractButton *a0)
    a0 = QPushButton('Hello World')
    one.removeButton(a0)
    a02 = QPushButton('a')
    other.removeButton(a02)

  def test_button_clicked(self) -> None:
    """What 'buttonClicked' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::buttonClicked(QAbstractButton *a0)
    a0 = QPushButton('Hello World')
    self.assertEmits(one.buttonClicked, (a0,), (a0,))
    a02 = QPushButton('a')
    self.assertEmits(other.buttonClicked, (a02,), (a02,))

  def test_button_pressed(self) -> None:
    """What 'buttonPressed' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::buttonPressed(QAbstractButton *a0)
    a0 = QPushButton('Hello World')
    self.assertEmits(one.buttonPressed, (a0,), (a0,))
    a02 = QPushButton('a')
    self.assertEmits(other.buttonPressed, (a02,), (a02,))

  def test_button_released(self) -> None:
    """What 'buttonReleased' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::buttonReleased(QAbstractButton *a0)
    a0 = QPushButton('Hello World')
    self.assertEmits(one.buttonReleased, (a0,), (a0,))
    a02 = QPushButton('a')
    self.assertEmits(other.buttonReleased, (a02,), (a02,))

  def test_button_toggled(self) -> None:
    """What 'buttonToggled' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::buttonToggled(QAbstractButton *a0, bool a1)
    a0 = QPushButton('Hello World')
    self.assertEmits(one.buttonToggled, (a0, True), (a0, True))
    a02 = QPushButton('a')
    self.assertEmits(other.buttonToggled, (a02, False), (a02, False))

  def test_id_clicked(self) -> None:
    """What 'idClicked' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::idClicked(int a0)
    self.assertEmits(one.idClicked, (2,), (2,))
    self.assertEmits(other.idClicked, (3,), (3,))

  def test_id_pressed(self) -> None:
    """What 'idPressed' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::idPressed(int a0)
    self.assertEmits(one.idPressed, (2,), (2,))
    self.assertEmits(other.idPressed, (3,), (3,))

  def test_id_released(self) -> None:
    """What 'idReleased' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::idReleased(int a0)
    self.assertEmits(one.idReleased, (2,), (2,))
    self.assertEmits(other.idReleased, (3,), (3,))

  def test_id_toggled(self) -> None:
    """What 'idToggled' answers."""
    one, other = self.one, self.other
    #  void QButtonGroup::idToggled(int a0, bool a1)
    self.assertEmits(one.idToggled, (2, True), (2, True))
    self.assertEmits(other.idToggled, (3, False), (3, False))
