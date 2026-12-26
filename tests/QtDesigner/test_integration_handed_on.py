"""
TestIntegrationHandedOn has a program's QDesignerIntegration ask Qt's own
form of what it writes: one called itself without end (the ledger's P335).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import List

from worktoy.work_test import BaseTest

from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtWidgets import QApplication

BEHAVIOUR = QDesignerIntegrationInterface.ResourceFileWatcherBehaviour


class Own(QDesignerIntegration):
  """Notes what it is asked, and asks Qt."""

  asked = []  # type: List[str]

  def resourceFileWatcherBehaviour(self) -> BEHAVIOUR:
    """How changed resources are met."""
    self.asked.append('behaviour')
    return super().resourceFileWatcherBehaviour()

  def features(self) -> QDesignerIntegrationInterface.Feature:
    """What the editor may do."""
    self.asked.append('features')
    return super().features()


class TestIntegrationHandedOn(BaseTest):
  """QDesignerIntegration, written on by a program."""

  @classmethod
  def setUpClass(cls) -> None:
    """The editor needs an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_own_form(self) -> None:
    """Each is asked once, and says what Qt's says."""
    plain = QDesignerIntegration(QDesignerFormEditorInterface())
    one = Own(QDesignerFormEditorInterface())
    self.assertEqual(one.resourceFileWatcherBehaviour(),
                     plain.resourceFileWatcherBehaviour())
    self.assertEqual(one.features(), plain.features())
    self.assertEqual(Own.asked, ['behaviour', 'features'])
