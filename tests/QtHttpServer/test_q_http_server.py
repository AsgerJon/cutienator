"""
TestQHttpServer asks each function of QHttpServer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtHttpServer import QHttpServer

from tests.charon_test import CharonTest


class TestQHttpServer(CharonTest):
  """The functions of QHttpServer."""


  def test_made(self) -> None:
    """What a new QHttpServer answers."""
    #  QHttpServer::QHttpServer(QObject *parent)
    parent = QObject()
    QHttpServer(parent)
    parent2 = QObject()
    QHttpServer(parent2)
