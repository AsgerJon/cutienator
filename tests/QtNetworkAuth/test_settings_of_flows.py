"""
TestSettingsOfFlows sets what an OAuth 2 flow can be told and reads it back,
and makes addresses with it. Nothing is asked of a network. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import List

from cutienator.QtCore import QByteArray, QCoreApplication, QSet, QUrl
from cutienator.QtCore import QUrlQuery
from cutienator.QtNetworkAuth import QAbstractOAuth, QAbstractOAuth2
from cutienator.QtNetworkAuth import QOAuth2AuthorizationCodeFlow
from cutienator.QtNetworkAuth import QOAuth2DeviceAuthorizationFlow

from tests.kept_test import KeptTest


class TestSettingsOfFlows(KeptTest):
  """QAbstractOAuth2, by the two classes built on it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The network's classes need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def test_settings(self) -> None:
    """Each is read back, and tells of a change."""
    mode = QAbstractOAuth2.NonceMode
    for make in (QOAuth2AuthorizationCodeFlow,
                 QOAuth2DeviceAuthorizationFlow):
      with self.subTest(make=make.__name__):
        one = make()
        for name, values in (
            ('userAgent', ('Hay/1.0', 'Hay/2.0')),
            ('clientIdentifier', ('me', 'you')),
            ('clientIdentifierSharedKey', ('key', 'other')),
            ('state', ('abc', 'def')), ('refreshToken', ('r1', 'r2')),
            ('token', ('t1', 't2')), ('nonce', ('n1', 'n2')),
            ('nonceMode', (mode.Enabled, mode.Disabled)),
            ('tokenUrl', (QUrl('https://example.org/token'),)),
            ('authorizationUrl', (QUrl('https://example.org/auth'),))):
          self.assertKept(one, name, *values)
        self.assertEqual(one.idToken(), '')
        self.assertFalse(one.expirationAt().isValid())
        self.assertEqual(
            one.status(), QAbstractOAuth.Status.NotAuthenticated)
        tokens = QSet[QByteArray]([
            QByteArray(b'read'), QByteArray(b'write')])
        told = []  # type: List[int]
        one.requestedScopeTokensChanged.connect(lambda *_: told.append(1))
        one.setRequestedScopeTokens(tokens)
        self.assertEqual(sorted(
            bytes(each) for each in one.requestedScopeTokens()), [
                b'read', b'write'])
        self.assertEqual(told, [1])
        self.assertEqual(len(one.grantedScopeTokens()), 0)

  def test_address(self) -> None:
    """An address that carries the token."""
    one = QOAuth2AuthorizationCodeFlow()
    one.setToken('secret')
    url = one.createAuthenticatedUrl(QUrl('https://example.org/a?b=1'))
    query = QUrlQuery(url)
    self.assertEqual(query.queryItemValue('access_token'), 'secret')
    self.assertEqual(url.host(), 'example.org')
    self.assertEqual(one.responseType(), 'code')
