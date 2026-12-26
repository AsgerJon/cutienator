"""
TestWorn has the program wear a style of its own built on QStyleKitStyle. By
hand: Qt calls the style as the application puts it on, and Charon makes no
class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtLabsStyleKit import QStyleKitStyle
from cutienator.QtWidgets import QApplication, QCommonStyle, QStyle
from cutienator.QtWidgets import QStyleHintReturnMask, QStyleOption
from cutienator.QtWidgets import QWidget

from tests.kept_test import KeptTest

HINT = QStyle.StyleHint


class Own(QStyleKitStyle):
  """Notes what Qt asks of it, and hands it on."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    self.seen = []  # type: List[Any]
    super().__init__()

  def polish(self, what: Any) -> Any:
    """Hands it on."""
    self.seen.append(('polish', what))
    return super().polish(what)

  def unpolish(self, what: Any) -> None:
    """Hands it on."""
    self.seen.append(('unpolish', what))
    super().unpolish(what)

  def styleHint(self, hint: Any, option: Any = None, widget: Any = None,
                more: Any = None) -> int:
    """Hands it on."""
    said = super().styleHint(hint, option, widget, more)
    self.seen.append(('styleHint', hint, said))
    return said


class TestWorn(KeptTest):
  """QStyleKitStyle."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application that wears it."""
    super().setUpClass()
    if 'QtLabsStyleKit' not in Rituals.getInstalledParts():
      raise SkipTest('QtLabsStyleKit is not installed here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_put_on(self) -> None:
    """The application puts it on, and takes it off for the next."""
    one, two = Own(), Own()
    self.app.setStyle(one)
    self.assertIn(('polish', self.app), one.seen)
    self.assertNotIn(('unpolish', self.app), one.seen)
    self.app.setStyle(two)
    self.assertIn(('polish', self.app), two.seen)
    self.assertIn(('unpolish', self.app), one.seen)
    self.app.setStyle('Fusion')

  def test_hints(self) -> None:
    """Some hints are its own, and the others those of all styles."""
    one, plain, widget = Own(), QCommonStyle(), QWidget()
    option = QStyleOption()
    option.initFrom(widget)
    for hint, wanted in (
        (HINT.SH_SpinBox_SelectOnStep, 0), (HINT.SH_ToolBar_Movable, 0),
        (HINT.SH_TabBar_PreferNoArrows, 0), (HINT.SH_Menu_MouseTracking, 1),
        (HINT.SH_MenuBar_MouseTracking, 1), (HINT.SH_Menu_Scrollable, 1)):
      with self.subTest(hint=hint):
        self.assertEqual(one.styleHint(hint), wanted)
        self.assertEqual(one.styleHint(hint, option, widget), wanted)
    for hint in (HINT.SH_EtchDisabledText, HINT.SH_ToolTip_WakeUpDelay,
                 HINT.SH_ItemView_ActivateItemOnSingleClick,
                 HINT.SH_LineEdit_PasswordCharacter):
      self.assertEqual(one.styleHint(hint, option, widget),
                       plain.styleHint(hint, option, widget), hint)

  def test_more_than_a_number(self) -> None:
    """A hint may give more, as the shape of a rubber band."""
    one, plain, widget = Own(), QCommonStyle(), QWidget()
    option = QStyleOption()
    option.initFrom(widget)
    answers = []  # type: List[Any]
    for style in (one, plain):
      more = QStyleHintReturnMask()
      answers.append((style.styleHint(
          HINT.SH_RubberBand_Mask, option, widget, more), more.region))
    self.assertEqual(answers[0], answers[1])
