"""
TestQWaylandKeymap asks each function of QWaylandKeymap what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandKeymap

from tests.charon_test import CharonTest


class TestQWaylandKeymap(CharonTest):
  """The functions of QWaylandKeymap."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandKeymap()
    self.other = QWaylandKeymap()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandKeymap::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandKeymap.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandKeymap.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandKeymap.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandKeymap.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandKeymap::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QString QWaylandKeymap::layout() const
    self.assertAnswer(one.layout(), '')
    self.assertAnswer(other.layout(), '')

  def test_variant(self) -> None:
    """What 'variant' answers."""
    one, other = self.one, self.other
    #  QString QWaylandKeymap::variant() const
    self.assertAnswer(one.variant(), '')
    self.assertAnswer(other.variant(), '')

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  QString QWaylandKeymap::options() const
    self.assertAnswer(one.options(), '')
    self.assertAnswer(other.options(), '')

  def test_rules(self) -> None:
    """What 'rules' answers."""
    one, other = self.one, self.other
    #  QString QWaylandKeymap::rules() const
    self.assertAnswer(one.rules(), '')
    self.assertAnswer(other.rules(), '')

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QString QWaylandKeymap::model() const
    self.assertAnswer(one.model(), '')
    self.assertAnswer(other.model(), '')

  def test_set_layout(self) -> None:
    """What 'setLayout' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::setLayout(const QString &layout)
    one.setLayout('Hello World')
    self.assertAnswer(one.layout(), 'Hello World')
    other.setLayout('abcdefgh')
    self.assertAnswer(other.layout(), 'abcdefgh')

  def test_set_variant(self) -> None:
    """What 'setVariant' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::setVariant(const QString &variant)
    one.setVariant('Hello World')
    self.assertAnswer(one.variant(), 'Hello World')
    other.setVariant('abcdefgh')
    self.assertAnswer(other.variant(), 'abcdefgh')

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::setOptions(const QString &options)
    one.setOptions('Hello World')
    self.assertAnswer(one.options(), 'Hello World')
    other.setOptions('abcdefgh')
    self.assertAnswer(other.options(), 'abcdefgh')

  def test_set_rules(self) -> None:
    """What 'setRules' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::setRules(const QString &rules)
    one.setRules('Hello World')
    self.assertAnswer(one.rules(), 'Hello World')
    other.setRules('abcdefgh')
    self.assertAnswer(other.rules(), 'abcdefgh')

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::setModel(const QString &model)
    one.setModel('Hello World')
    self.assertAnswer(one.model(), 'Hello World')
    other.setModel('abcdefgh')
    self.assertAnswer(other.model(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QWaylandKeymap answers."""
    #  QWaylandKeymap::QWaylandKeymap(const QString &layout, const QString
    #      &variant, const QString &options, const QString &model, const
    #      QString &rules, QObject *parent)
    parent = QObject()
    made = QWaylandKeymap(
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        parent)
    self.assertAnswer(made.layout(), 'Hello World')
    self.assertAnswer(made.variant(), 'abcdefgh')
    self.assertAnswer(made.options(), 'x=1; y=2')
    self.assertAnswer(made.rules(), 'abcdefgh')
    self.assertAnswer(made.model(), 'Hello World')
    parent2 = QObject()
    made = QWaylandKeymap(
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        parent2)
    self.assertAnswer(made.layout(), 'abcdefgh')
    self.assertAnswer(made.variant(), 'x=1; y=2')
    self.assertAnswer(made.options(), 'Hello World')
    self.assertAnswer(made.rules(), 'x=1; y=2')
    self.assertAnswer(made.model(), 'abcdefgh')
    made = QWaylandKeymap()
    made = QWaylandKeymap('Hello World')
    self.assertAnswer(made.layout(), 'Hello World')
    made = QWaylandKeymap('Hello World', 'abcdefgh')
    self.assertAnswer(made.layout(), 'Hello World')
    self.assertAnswer(made.variant(), 'abcdefgh')
    made = QWaylandKeymap('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.layout(), 'Hello World')
    self.assertAnswer(made.variant(), 'abcdefgh')
    self.assertAnswer(made.options(), 'x=1; y=2')
    made = QWaylandKeymap(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.layout(), 'Hello World')
    self.assertAnswer(made.variant(), 'abcdefgh')
    self.assertAnswer(made.options(), 'x=1; y=2')
    self.assertAnswer(made.model(), 'Hello World')
    made = QWaylandKeymap(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertAnswer(made.layout(), 'Hello World')
    self.assertAnswer(made.variant(), 'abcdefgh')
    self.assertAnswer(made.options(), 'x=1; y=2')
    self.assertAnswer(made.rules(), 'abcdefgh')
    self.assertAnswer(made.model(), 'Hello World')

  def test_layout_changed(self) -> None:
    """What 'layoutChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::layoutChanged()
    self.assertEmits(one.layoutChanged, (), ())
    self.assertEmits(other.layoutChanged, (), ())

  def test_variant_changed(self) -> None:
    """What 'variantChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::variantChanged()
    self.assertEmits(one.variantChanged, (), ())
    self.assertEmits(other.variantChanged, (), ())

  def test_options_changed(self) -> None:
    """What 'optionsChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::optionsChanged()
    self.assertEmits(one.optionsChanged, (), ())
    self.assertEmits(other.optionsChanged, (), ())

  def test_rules_changed(self) -> None:
    """What 'rulesChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::rulesChanged()
    self.assertEmits(one.rulesChanged, (), ())
    self.assertEmits(other.rulesChanged, (), ())

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandKeymap::modelChanged()
    self.assertEmits(one.modelChanged, (), ())
    self.assertEmits(other.modelChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandKeymap::data()
    one.data()
    other.data()
