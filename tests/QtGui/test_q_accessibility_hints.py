"""
TestQAccessibilityHints asks each function of QAccessibilityHints what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, Qt
from cutienator.QtGui import QAccessibilityHints, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibilityHints(CharonTest):
  """The functions of QAccessibilityHints."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibilityHints()
    self.other = QAccessibilityHints()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAccessibilityHints::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAccessibilityHints.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAccessibilityHints.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAccessibilityHints.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAccessibilityHints.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAccessibilityHints::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_contrast_preference(self) -> None:
    """What 'contrastPreference' answers."""
    one, other = self.one, self.other
    #  Qt::ContrastPreference QAccessibilityHints::contrastPreference() const
    self.assertAnswer(
        one.contrastPreference(), Qt.ContrastPreference.NoPreference)
    self.assertAnswer(
        other.contrastPreference(), Qt.ContrastPreference.NoPreference)

  def test_motion_preference(self) -> None:
    """What 'motionPreference' answers."""
    one, other = self.one, self.other
    #  Qt::MotionPreference QAccessibilityHints::motionPreference() const
    self.assertAnswer(
        one.motionPreference(), Qt.MotionPreference.NoPreference)
    self.assertAnswer(
        other.motionPreference(), Qt.MotionPreference.NoPreference)

  def test_made(self) -> None:
    """What a new QAccessibilityHints answers."""
    #  QAccessibilityHints::QAccessibilityHints(QObject *parent)
    parent = QObject()
    made = QAccessibilityHints(parent)
    parent2 = QObject()
    made = QAccessibilityHints(parent2)
    made = QAccessibilityHints()

  def test_contrast_preference_changed(self) -> None:
    """What 'contrastPreferenceChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QAccessibilityHints::contrastPreferenceChanged(Qt::ContrastPrefere
    #      nce contrastPreference)
    self.assertEmits(
        one.contrastPreferenceChanged,
        (Qt.ContrastPreference.HighContrast,),
        (Qt.ContrastPreference.HighContrast,))
    self.assertEmits(
        other.contrastPreferenceChanged,
        (Qt.ContrastPreference.HighContrast,),
        (Qt.ContrastPreference.HighContrast,))

  def test_motion_preference_changed(self) -> None:
    """What 'motionPreferenceChanged' answers."""
    one, other = self.one, self.other
    #  void QAccessibilityHints::motionPreferenceChanged(Qt::MotionPreference
    #      motionPreference)
    self.assertEmits(
        one.motionPreferenceChanged,
        (Qt.MotionPreference.ReducedMotion,),
        (Qt.MotionPreference.ReducedMotion,))
    self.assertEmits(
        other.motionPreferenceChanged,
        (Qt.MotionPreference.ReducedMotion,),
        (Qt.MotionPreference.ReducedMotion,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAccessibilityHints::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

class TestQAccessibilityHintsOfQt(TestQAccessibilityHints):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
