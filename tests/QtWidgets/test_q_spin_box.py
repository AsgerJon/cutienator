"""
TestQSpinBox asks each function of QSpinBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtWidgets import QAbstractSpinBox, QApplication, QSpinBox
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQSpinBox(CharonTest):
  """The functions of QSpinBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpinBox()
    self.other = QSpinBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSpinBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSpinBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSpinBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpinBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSpinBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSpinBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::value() const
    self.assertAnswer(one.value(), 0)
    self.assertAnswer(other.value(), 0)

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QString QSpinBox::prefix() const
    self.assertAnswer(one.prefix(), '')
    self.assertAnswer(other.prefix(), '')

  def test_suffix(self) -> None:
    """What 'suffix' answers."""
    one, other = self.one, self.other
    #  QString QSpinBox::suffix() const
    self.assertAnswer(one.suffix(), '')
    self.assertAnswer(other.suffix(), '')

  def test_clean_text(self) -> None:
    """What 'cleanText' answers."""
    one, other = self.one, self.other
    #  QString QSpinBox::cleanText() const
    self.assertAnswer(one.cleanText(), '')
    self.assertAnswer(other.cleanText(), '')

  def test_single_step(self) -> None:
    """What 'singleStep' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::singleStep() const
    self.assertAnswer(one.singleStep(), 1)
    self.assertAnswer(other.singleStep(), 1)

  def test_minimum(self) -> None:
    """What 'minimum' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::minimum() const
    self.assertAnswer(one.minimum(), 0)
    self.assertAnswer(other.minimum(), 0)

  def test_maximum(self) -> None:
    """What 'maximum' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::maximum() const
    self.assertAnswer(one.maximum(), 99)
    self.assertAnswer(other.maximum(), 99)

  def test_step_type(self) -> None:
    """What 'stepType' answers."""
    one, other = self.one, self.other
    #  StepType QSpinBox::stepType() const
    self.assertAnswer(
        one.stepType(), QAbstractSpinBox.StepType.DefaultStepType)
    self.assertAnswer(
        other.stepType(), QAbstractSpinBox.StepType.DefaultStepType)

  def test_display_integer_base(self) -> None:
    """What 'displayIntegerBase' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::displayIntegerBase() const
    self.assertAnswer(one.displayIntegerBase(), 10)
    self.assertAnswer(other.displayIntegerBase(), 10)

  def test_value_from_text(self) -> None:
    """What 'valueFromText' answers."""
    one, other = self.one, self.other
    #  int QSpinBox::valueFromText(const QString &text) const
    self.assertAnswer(one.valueFromText('Hello World'), 0)
    self.assertAnswer(other.valueFromText('abcdefgh'), 0)

  def test_set_prefix(self) -> None:
    """What 'setPrefix' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setPrefix(const QString &prefix)
    one.setPrefix('Hello World')
    self.assertAnswer(one.prefix(), 'Hello World')
    self.assertAnswer(one.hasAcceptableInput(), True)
    other.setPrefix('abcdefgh')
    self.assertAnswer(other.prefix(), 'abcdefgh')
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_set_suffix(self) -> None:
    """What 'setSuffix' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setSuffix(const QString &suffix)
    one.setSuffix('Hello World')
    self.assertAnswer(one.suffix(), 'Hello World')
    self.assertAnswer(one.hasAcceptableInput(), True)
    other.setSuffix('abcdefgh')
    self.assertAnswer(other.suffix(), 'abcdefgh')
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_set_single_step(self) -> None:
    """What 'setSingleStep' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setSingleStep(int val)
    one.setSingleStep(2)
    self.assertAnswer(one.singleStep(), 2)
    self.assertAnswer(one.hasAcceptableInput(), True)
    other.setSingleStep(3)
    self.assertAnswer(other.singleStep(), 3)
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_set_minimum(self) -> None:
    """What 'setMinimum' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setMinimum(int min)
    one.setMinimum(2)
    self.assertAnswer(one.value(), 2)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.hasAcceptableInput(), True)
    other.setMinimum(3)
    self.assertAnswer(other.value(), 3)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_set_maximum(self) -> None:
    """What 'setMaximum' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setMaximum(int max)
    one.setMaximum(2)
    self.assertAnswer(one.maximum(), 2)
    other.setMaximum(3)
    self.assertAnswer(other.maximum(), 3)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setRange(int min, int max)
    one.setRange(2, 3)
    self.assertAnswer(one.value(), 2)
    self.assertAnswer(one.minimum(), 2)
    self.assertAnswer(one.maximum(), 3)
    self.assertAnswer(one.hasAcceptableInput(), True)
    other.setRange(3, 5)
    self.assertAnswer(other.value(), 3)
    self.assertAnswer(other.minimum(), 3)
    self.assertAnswer(other.maximum(), 5)
    self.assertAnswer(other.hasAcceptableInput(), True)

  def test_set_step_type(self) -> None:
    """What 'setStepType' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setStepType(StepType stepType)
    one.setStepType(QAbstractSpinBox.StepType.AdaptiveDecimalStepType)
    self.assertAnswer(
        one.stepType(), QAbstractSpinBox.StepType.AdaptiveDecimalStepType)
    other.setStepType(QAbstractSpinBox.StepType.AdaptiveDecimalStepType)
    self.assertAnswer(
        other.stepType(), QAbstractSpinBox.StepType.AdaptiveDecimalStepType)

  def test_set_display_integer_base(self) -> None:
    """What 'setDisplayIntegerBase' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setDisplayIntegerBase(int base)
    one.setDisplayIntegerBase(2)
    self.assertAnswer(one.cleanText(), '0')
    self.assertAnswer(one.displayIntegerBase(), 2)
    self.assertAnswer(one.hasAcceptableInput(), True)
    self.assertAnswer(one.text(), '0')
    other.setDisplayIntegerBase(3)
    self.assertAnswer(other.cleanText(), '0')
    self.assertAnswer(other.displayIntegerBase(), 3)
    self.assertAnswer(other.hasAcceptableInput(), True)
    self.assertAnswer(other.text(), '0')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::setValue(int val)
    one.setValue(2)
    self.assertAnswer(one.value(), 2)
    self.assertAnswer(one.hasAcceptableInput(), True)
    self.assertAnswer(
        one.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
    other.setValue(3)
    self.assertAnswer(other.value(), 3)
    self.assertAnswer(other.hasAcceptableInput(), True)
    self.assertAnswer(
        other.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_made(self) -> None:
    """What a new QSpinBox answers."""
    #  QSpinBox::QSpinBox(QWidget *parent)
    parent = QWidget()
    made = QSpinBox(parent)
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
    made = QSpinBox(parent2)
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
    made = QSpinBox()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSpinBox::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::valueChanged(int a0)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_text_changed(self) -> None:
    """What 'textChanged' answers."""
    one, other = self.one, self.other
    #  void QSpinBox::textChanged(const QString &a0)
    self.assertEmits(one.textChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textChanged, ('abcdefgh',), ('abcdefgh',))

class TestQSpinBoxOfQt(TestQSpinBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
