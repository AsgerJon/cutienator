"""
TestQWebEnginePermission asks each function of QWebEnginePermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEnginePermission

from tests.charon_test import CharonTest


class TestQWebEnginePermission(CharonTest):
  """The functions of QWebEnginePermission."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEnginePermission()
    self.other = QWebEnginePermission()

  def test_is_persistent(self) -> None:
    """What 'isPersistent' answers."""
    #  bool QWebEnginePermission::isPersistent(QWebEnginePermission::Permissi
    #      onType permissionType)
    self.assertAnswer(
        QWebEnginePermission.isPersistent(
            QWebEnginePermission.PermissionType.MediaAudioCapture),
        False)
    self.assertAnswer(
        QWebEnginePermission.isPersistent(
            QWebEnginePermission.PermissionType.LocalFontsAccess),
        True)
    self.assertAnswer(
        QWebEnginePermission.isPersistent(
            QWebEnginePermission.PermissionType.MouseLock),
        False)
    self.assertAnswer(
        QWebEnginePermission.isPersistent(
            QWebEnginePermission.PermissionType.DesktopVideoCapture),
        False)

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEnginePermission::origin() const
    self.assertAnswer(one.origin(), QUrl())
    self.assertAnswer(other.origin(), QUrl())

  def test_permission_type(self) -> None:
    """What 'permissionType' answers."""
    one, other = self.one, self.other
    #  PermissionType QWebEnginePermission::permissionType() const
    self.assertAnswer(
        one.permissionType(),
        QWebEnginePermission.PermissionType.Unsupported)
    self.assertAnswer(
        other.permissionType(),
        QWebEnginePermission.PermissionType.Unsupported)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  State QWebEnginePermission::state() const
    self.assertAnswer(one.state(), QWebEnginePermission.State.Invalid)
    self.assertAnswer(other.state(), QWebEnginePermission.State.Invalid)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QWebEnginePermission::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QWebEnginePermission &lhs, const
    #      QWebEnginePermission &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWebEnginePermission(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QWebEnginePermission &lhs, const
    #      QWebEnginePermission &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWebEnginePermission(), False)

  def test_made(self) -> None:
    """What a new QWebEnginePermission answers."""
    one, other = self.one, self.other
    #  QWebEnginePermission::QWebEnginePermission()
    made = QWebEnginePermission()
    #  QWebEnginePermission::QWebEnginePermission(const QWebEnginePermission
    #      &other)
    made = QWebEnginePermission(other)
    made = QWebEnginePermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePermission::swap(QWebEnginePermission &other)
    one.swap(other)
    other.swap(one)

  def test_grant(self) -> None:
    """What 'grant' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePermission::grant() const
    one.grant()
    other.grant()

  def test_deny(self) -> None:
    """What 'deny' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePermission::deny() const
    one.deny()
    other.deny()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QWebEnginePermission::reset() const
    one.reset()
    other.reset()
