"""
TestQMimeType asks each function of QMimeType what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMimeType, QStringList

from tests.charon_test import CharonTest


class TestQMimeType(CharonTest):
  """The functions of QMimeType."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMimeType()
    self.other = QMimeType()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QMimeType::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_default(self) -> None:
    """What 'isDefault' answers."""
    one, other = self.one, self.other
    #  bool QMimeType::isDefault() const
    self.assertAnswer(one.isDefault(), False)
    self.assertAnswer(other.isDefault(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::comment() const
    self.assertAnswer(one.comment(), '')
    self.assertAnswer(other.comment(), '')

  def test_generic_icon_name(self) -> None:
    """What 'genericIconName' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::genericIconName() const
    self.assertAnswer(one.genericIconName(), '-x-generic')
    self.assertAnswer(other.genericIconName(), '-x-generic')

  def test_icon_name(self) -> None:
    """What 'iconName' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::iconName() const
    self.assertAnswer(one.iconName(), '')
    self.assertAnswer(other.iconName(), '')

  def test_glob_patterns(self) -> None:
    """What 'globPatterns' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeType::globPatterns() const
    self.assertAnswer(one.globPatterns(), QStringList([]))
    self.assertAnswer(other.globPatterns(), QStringList([]))

  def test_parent_mime_types(self) -> None:
    """What 'parentMimeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeType::parentMimeTypes() const
    self.assertAnswer(
        one.parentMimeTypes(), QStringList(['application/octet-stream']))
    self.assertAnswer(
        other.parentMimeTypes(), QStringList(['application/octet-stream']))

  def test_all_ancestors(self) -> None:
    """What 'allAncestors' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeType::allAncestors() const
    self.assertAnswer(
        one.allAncestors(), QStringList(['application/octet-stream']))
    self.assertAnswer(
        other.allAncestors(), QStringList(['application/octet-stream']))

  def test_aliases(self) -> None:
    """What 'aliases' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeType::aliases() const
    self.assertAnswer(one.aliases(), QStringList([]))
    self.assertAnswer(other.aliases(), QStringList([]))

  def test_suffixes(self) -> None:
    """What 'suffixes' answers."""
    one, other = self.one, self.other
    #  QStringList QMimeType::suffixes() const
    self.assertAnswer(one.suffixes(), QStringList([]))
    self.assertAnswer(other.suffixes(), QStringList([]))

  def test_preferred_suffix(self) -> None:
    """What 'preferredSuffix' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::preferredSuffix() const
    self.assertAnswer(one.preferredSuffix(), '')
    self.assertAnswer(other.preferredSuffix(), '')

  def test_inherits(self) -> None:
    """What 'inherits' answers."""
    one, other = self.one, self.other
    #  bool QMimeType::inherits(const QString &mimeTypeName) const
    self.assertAnswer(one.inherits('Hello World'), False)
    self.assertAnswer(other.inherits('abcdefgh'), False)
    self.assertAnswer(one.inherits('x=1; y=2'), False)
    self.assertAnswer(other.inherits('Hello World'), False)

  def test_filter_string(self) -> None:
    """What 'filterString' answers."""
    one, other = self.one, self.other
    #  QString QMimeType::filterString() const
    self.assertAnswer(one.filterString(), '')
    self.assertAnswer(other.filterString(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMimeType &lhs, const QMimeType &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMimeType(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMimeType &lhs, const QMimeType &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMimeType(), False)

  def test_made(self) -> None:
    """What a new QMimeType answers."""
    one, other = self.one, self.other
    #  QMimeType::QMimeType()
    made = QMimeType()
    #  QMimeType::QMimeType(const QMimeType &other)
    made = QMimeType(other)
    made = QMimeType(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMimeType::swap(QMimeType &other)
    one.swap(other)
    other.swap(one)
