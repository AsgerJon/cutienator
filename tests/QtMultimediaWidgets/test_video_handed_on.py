"""
TestVideoHandedOn has a program's QVideoWidget take what Qt sends it and hand
it on, gives it pictures, and has it fill the screen. By hand: Charon has no
picture of a video, and no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QSize
from cutienator.QtWidgets import QApplication

from tests.handed_on import HandedOn


class TestVideoHandedOn(HandedOn):
  """QVideoWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the two packages."""
    super().setUpClass()
    for name in ('QtMultimedia', 'QtMultimediaWidgets'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a widget needs a QApplication')

  def make(self, kind: type) -> Any:
    """Gives one, on the screen."""
    one = kind()
    one.resize(120, 80)
    one.show()
    self.work()
    return one

  def test_events(self) -> None:
    """It does with each event as Qt's own does."""
    from cutienator.QtMultimediaWidgets import QVideoWidget
    self.assertHandedOn(
        QVideoWidget, ('showEvent', 'moveEvent', 'resizeEvent', 'hideEvent'),
        self.make, lambda one: (one.isVisible(), one.size(), [
            child.size() for child in one.children()
            if child.isWidgetType()]))

  def test_size_of_a_picture(self) -> None:
    """It wants to be as large as the pictures of the video."""
    from cutienator.QtMultimedia import QVideoFrame, QVideoFrameFormat
    from cutienator.QtMultimediaWidgets import QVideoWidget
    own = self.handingOn(QVideoWidget, 'sizeHint')
    one = own()
    self.assertFalse(one.sizeHint().isValid())
    kind = QVideoFrameFormat.PixelFormat.Format_ARGB8888
    for size in (QSize(64, 48), QSize(32, 24)):
      one.videoSink().setVideoFrame(
          QVideoFrame(QVideoFrameFormat(size, kind)))
      self.until(lambda: one.videoSink().videoSize() == size)
      self.assertEqual(one.sizeHint(), size)
      del own.taken[:]
      one.adjustSize()
      self.assertIn('sizeHint', own.taken)

  def test_on_all_of_the_screen(self) -> None:
    """It says so as it goes there, and as it comes back."""
    from cutienator.QtMultimediaWidgets import QVideoWidget
    one, heard = self.make(QVideoWidget), []
    one.fullScreenChanged.connect(heard.append)
    for wanted in (True, False):
      one.setFullScreen(wanted)
      self.until(lambda: heard and heard[-1] == wanted)
      self.assertEqual(one.isFullScreen(), wanted)
      self.assertTrue(one.isVisible())
    self.assertEqual(heard, [True, False])
    one.hide()
