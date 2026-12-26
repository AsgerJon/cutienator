"""
TestQVirtualKeyboardDictionaryManager asks each function of
QVirtualKeyboardDictionaryManager what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardDictionaryManager

from tests.charon_test import CharonTest


class TestQVirtualKeyboardDictionaryManager(CharonTest):
  """The functions of QVirtualKeyboardDictionaryManager."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVirtualKeyboardDictionaryManager.instance()
    self.other = QVirtualKeyboardDictionaryManager.instance()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardDictionaryManager::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QVirtualKeyboardDictionaryManager.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardDictionaryManager.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardDictionaryManager.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardDictionaryManager.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_instance(self) -> None:
    """What 'instance' answers."""
    #  QVirtualKeyboardDictionaryManager
    #      *QVirtualKeyboardDictionaryManager::instance()
    self.assertIs(
        type(QVirtualKeyboardDictionaryManager.instance()),
        QVirtualKeyboardDictionaryManager)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardDictionaryManager::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_available_dictionaries(self) -> None:
    """What 'availableDictionaries' answers."""
    one, other = self.one, self.other
    #  QStringList QVirtualKeyboardDictionaryManager::availableDictionaries()
    #      const
    self.assertAnswer(one.availableDictionaries(), QStringList([]))
    self.assertAnswer(other.availableDictionaries(), QStringList([]))

  def test_base_dictionaries(self) -> None:
    """What 'baseDictionaries' answers."""
    one, other = self.one, self.other
    #  QStringList QVirtualKeyboardDictionaryManager::baseDictionaries()
    #      const
    self.assertAnswer(one.baseDictionaries(), QStringList([]))
    self.assertAnswer(other.baseDictionaries(), QStringList([]))

  def test_extra_dictionaries(self) -> None:
    """What 'extraDictionaries' answers."""
    one, other = self.one, self.other
    #  QStringList QVirtualKeyboardDictionaryManager::extraDictionaries()
    #      const
    self.assertAnswer(one.extraDictionaries(), QStringList([]))
    self.assertAnswer(other.extraDictionaries(), QStringList([]))

  def test_active_dictionaries(self) -> None:
    """What 'activeDictionaries' answers."""
    one, other = self.one, self.other
    #  QStringList QVirtualKeyboardDictionaryManager::activeDictionaries()
    #      const
    self.assertAnswer(one.activeDictionaries(), QStringList([]))
    self.assertAnswer(other.activeDictionaries(), QStringList([]))

  def test_dictionary(self) -> None:
    """What 'dictionary' answers."""
    one, other = self.one, self.other
    #  QVirtualKeyboardDictionary
    #      *QVirtualKeyboardDictionaryManager::dictionary(const QString
    #      &name) const
    self.assertIsNone(one.dictionary('Hello World'))
    self.assertIsNone(other.dictionary('abcdefgh'))

  def test_set_base_dictionaries(self) -> None:
    """What 'setBaseDictionaries' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::setBaseDictionaries(const
    #      QStringList &baseDictionaries)
    one.setBaseDictionaries(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setBaseDictionaries(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_extra_dictionaries(self) -> None:
    """What 'setExtraDictionaries' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::setExtraDictionaries(const
    #      QStringList &extraDictionaries)
    one.setExtraDictionaries(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setExtraDictionaries(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_available_dictionaries_changed(self) -> None:
    """What 'availableDictionariesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::availableDictionariesChanged()
    self.assertEmits(one.availableDictionariesChanged, (), ())
    self.assertEmits(other.availableDictionariesChanged, (), ())

  def test_base_dictionaries_changed(self) -> None:
    """What 'baseDictionariesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::baseDictionariesChanged()
    self.assertEmits(one.baseDictionariesChanged, (), ())
    self.assertEmits(other.baseDictionariesChanged, (), ())

  def test_extra_dictionaries_changed(self) -> None:
    """What 'extraDictionariesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::extraDictionariesChanged()
    self.assertEmits(one.extraDictionariesChanged, (), ())
    self.assertEmits(other.extraDictionariesChanged, (), ())

  def test_active_dictionaries_changed(self) -> None:
    """What 'activeDictionariesChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardDictionaryManager::activeDictionariesChanged()
    self.assertEmits(one.activeDictionariesChanged, (), ())
    self.assertEmits(other.activeDictionariesChanged, (), ())
