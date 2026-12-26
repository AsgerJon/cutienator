"""
TestAskedAsQtDoes calls what an application calls of a QStyleKitStyle, the
way it goes for one Qt made itself: Python asks C++, and C++ asks the
object. By hand: Charon has no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.QtCore import QRect
from cutienator.QtWidgets import QApplication, QStyle, QStyleHintReturnMask
from cutienator.QtWidgets import QStyleOption, QWidget
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts

if 'QtLabsStyleKit' not in Rituals.getInstalledParts():
  raise SkipTest('QtLabsStyleKit is not installed here')

from cutienator.QtLabsStyleKit import QStyleKitStyle

HINT = QStyle.StyleHint


class TestAskedAsQtDoes(AskedThroughCpp):
  """QStyleKitStyle."""

  @classmethod
  def setUpClass(cls) -> None:
    """A style needs an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_asked(self) -> None:
    """A hint, and the application that puts it on."""
    base, option = QStyleKitStyle, QStyleOption()
    option.rect = QRect(1, 2, 3, 4)
    self.asked(base, 'styleHint', HINT.SH_RubberBand_Mask, option,
               QWidget(), QStyleHintReturnMask(), answer=77)
    self.asked(base, 'polish', self.app)
    self.asked(base, 'unpolish', self.app)

  def test_answers_of_qt(self) -> None:
    """What it says by itself is what it says to a program's super()."""
    one, option = QStyleKitStyle(), QStyleOption()
    hints = (HINT.SH_DialogButtonLayout, HINT.SH_UnderlineShortcut,
             HINT.SH_LineEdit_PasswordCharacter)
    plain = [one.styleHint(each, option) for each in hints]
    self.assertGreater(plain[-1], 0)
    with asQts(one):
      self.assertEqual(
          [one.styleHint(each, option, None, None) for each in hints], plain)
      self.assertIsNone(one.polish(self.app))
      self.assertIsNone(one.unpolish(self.app))
