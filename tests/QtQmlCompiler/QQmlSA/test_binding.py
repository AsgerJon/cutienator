"""
TestBinding asks each function of Binding what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler import QQmlSA
from cutienator.QtQmlCompiler.QQmlSA import Binding, Element, SourceLocation

from tests.charon_test import CharonTest


class TestBinding(CharonTest):
  """The functions of Binding."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Binding()
    self.other = Binding()

  def test_group_type(self) -> None:
    """What 'groupType' answers."""
    one, other = self.one, self.other
    #  Element QQmlSA::Binding::groupType() const
    given = one.groupType()
    self.assertIs(type(given), Element)
    given = other.groupType()
    self.assertIs(type(given), Element)

  def test_binding_scope(self) -> None:
    """What 'bindingScope' answers."""
    one, other = self.one, self.other
    #  Element QQmlSA::Binding::bindingScope() const
    given = one.bindingScope()
    self.assertIs(type(given), Element)
    given = other.bindingScope()
    self.assertIs(type(given), Element)

  def test_binding_type(self) -> None:
    """What 'bindingType' answers."""
    one, other = self.one, self.other
    #  BindingType QQmlSA::Binding::bindingType() const
    self.assertAnswer(one.bindingType(), QQmlSA.BindingType.Invalid)
    self.assertAnswer(other.bindingType(), QQmlSA.BindingType.Invalid)

  def test_string_value(self) -> None:
    """What 'stringValue' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Binding::stringValue() const
    self.assertAnswer(one.stringValue(), '')
    self.assertAnswer(other.stringValue(), '')

  def test_property_name(self) -> None:
    """What 'propertyName' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::Binding::propertyName() const
    self.assertAnswer(one.propertyName(), '')
    self.assertAnswer(other.propertyName(), '')

  def test_is_attached(self) -> None:
    """What 'isAttached' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Binding::isAttached() const
    self.assertAnswer(one.isAttached(), False)
    self.assertAnswer(other.isAttached(), False)

  def test_attached_type(self) -> None:
    """What 'attachedType' answers."""
    one, other = self.one, self.other
    #  Element QQmlSA::Binding::attachedType() const
    given = one.attachedType()
    self.assertIs(type(given), Element)
    given = other.attachedType()
    self.assertIs(type(given), Element)

  def test_attaching_type(self) -> None:
    """What 'attachingType' answers."""
    one, other = self.one, self.other
    #  Element QQmlSA::Binding::attachingType() const
    given = one.attachingType()
    self.assertIs(type(given), Element)
    given = other.attachingType()
    self.assertIs(type(given), Element)

  def test_source_location(self) -> None:
    """What 'sourceLocation' answers."""
    one, other = self.one, self.other
    #  QQmlSA::SourceLocation QQmlSA::Binding::sourceLocation() const
    given = one.sourceLocation()
    self.assertIs(type(given), SourceLocation)
    given = other.sourceLocation()
    self.assertIs(type(given), SourceLocation)

  def test_number_value(self) -> None:
    """What 'numberValue' answers."""
    one, other = self.one, self.other
    #  double QQmlSA::Binding::numberValue() const
    self.assertAnswer(one.numberValue(), 0.0)
    self.assertAnswer(other.numberValue(), 0.0)

  def test_script_kind(self) -> None:
    """What 'scriptKind' answers."""
    one, other = self.one, self.other
    #  ScriptBindingKind QQmlSA::Binding::scriptKind() const
    self.assertAnswer(one.scriptKind(), QQmlSA.ScriptBindingKind.Invalid)
    self.assertAnswer(other.scriptKind(), QQmlSA.ScriptBindingKind.Invalid)

  def test_has_object(self) -> None:
    """What 'hasObject' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Binding::hasObject() const
    self.assertAnswer(one.hasObject(), False)
    self.assertAnswer(other.hasObject(), False)

  def test_object_type(self) -> None:
    """What 'objectType' answers."""
    one, other = self.one, self.other
    #  Element QQmlSA::Binding::objectType() const
    given = one.objectType()
    self.assertIs(type(given), Element)
    given = other.objectType()
    self.assertIs(type(given), Element)

  def test_has_undefined_script_value(self) -> None:
    """What 'hasUndefinedScriptValue' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Binding::hasUndefinedScriptValue() const
    self.assertAnswer(one.hasUndefinedScriptValue(), False)
    self.assertAnswer(other.hasUndefinedScriptValue(), False)

  def test_has_function_script_value(self) -> None:
    """What 'hasFunctionScriptValue' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::Binding::hasFunctionScriptValue() const
    self.assertAnswer(one.hasFunctionScriptValue(), False)
    self.assertAnswer(other.hasFunctionScriptValue(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const Binding &lhs, const Binding &rhs)
    self.assertAnswer(one == Binding(), True)
    self.assertAnswer(other == Binding(), True)
    self.assertAnswer(one == Binding(), True)
    self.assertAnswer(other == Binding(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const Binding &lhs, const Binding &rhs)
    self.assertAnswer(one != Binding(), False)
    self.assertAnswer(other != Binding(), False)
    self.assertAnswer(one != Binding(), False)
    self.assertAnswer(other != Binding(), False)

  def test_made(self) -> None:
    """What a new Binding answers."""
    #  QQmlSA::Binding::Binding()
    made = Binding()
    #  QQmlSA::Binding::Binding(const Binding &a0)
    made = Binding(Binding())
    made = Binding(Binding())
