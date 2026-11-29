"""
Cute Video is the second example program of cutienator: a small video
editor with a timeline, written in Python on the cute classes of
QtCore, QtGui, QtWidgets and QtMultimedia. It is a non-linear editor:
clips are put, moved, trimmed and split anywhere on a timeline.

What it does
------------

- Media: video files and still images, imported, each with a small
  picture, its length and whether it has sound.
- Media dropped in from outside, or imported; dragged to the timeline.
- A timeline of three tracks: the video track, of clips of video and
  still images; the title track, of lines of text over the picture; and
  the audio track, the outline of the sound of the video clips. Clips
  are moved and trimmed by dragging, split at the playhead or where the
  menu of the right button is opened, chosen together by a rectangle of
  the right button, and fade in and out; video clips may be muted. A
  delete leaves the time the clips took empty; a ripple delete takes it
  away.
- A preview that plays the timeline with sound, and moves frame by
  frame.
- Undo and redo of every step, and projects saved as '.cutevideo'.
- Export to MP4, with sound, at a size and rate chosen.

How to run it
-------------

From the root of the repository. The target files of QtCore, QtGui,
QtWidgets and QtMultimedia must be built on the machine first, once:

  PYTHONPATH=src python bin/check_summon.py report.txt \\
      QtCore QtGui QtWidgets QtMultimedia
  PYTHONPATH=src python -m examples.cute_video

What it shows of cutienator
---------------------------

cutienator has no signals yet, and QtMultimedia tells of most things
by signals: when a file is loaded, when a frame is shown, when the
recorder takes the next frame. So Cute Video asks instead: the
'Transport' at each tick of a timer, the export by running Qt's events
until the answer is there; see 'Pump'. The menus, the buttons and the
widgets reach Python as in Cute Paint, through functions Qt calls
itself; see 'cute_kit'.

The sound of the export is made in Python: 'QAudioBuffer.data' gives
the bytes of the sound Qt decodes, and the bytes of the sound it
encodes; see 'SoundMixer'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ..cute_kit import Theme
from ._pump import Pump
from ._media_item import MediaItem
from ._media_probe import MediaProbe
from ._clip import Clip
from ._project import Project
from ._project_file import ProjectFile
from ._frame_source import FrameSource
from ._frame_bank import FrameBank
from ._compositor import Compositor
from ._sound_mixer import SoundMixer
from ._exporter import Exporter
from ._waveform import Waveform
from ._waveform_bank import WaveformBank
from ._transport import Transport
from ._video_icons import VideoIcons
from ._preview import Preview
from ._transport_bar import TransportBar
from ._timeline import Timeline
from ._media_bin import MediaBin
from ._clip_panel import ClipPanel
from ._export_dialog import ExportDialog
from ._video_window import VideoWindow

__all__ = [
    'Pump', 'MediaItem', 'MediaProbe', 'Clip', 'Project', 'ProjectFile',
    'FrameSource', 'FrameBank', 'Compositor', 'SoundMixer', 'Exporter',
    'Waveform', 'WaveformBank', 'Transport', 'VideoIcons', 'Preview',
    'TransportBar', 'Timeline', 'MediaBin', 'ClipPanel', 'ExportDialog',
    'VideoWindow', 'main',
]


def main() -> int:
  """Opens the window of Cute Video on an empty project, and gives what
  the loop of events of Qt ended with."""
  import sys
  from cutienator.QtWidgets import QApplication
  app = QApplication(sys.argv)
  Theme.apply(app)
  window = VideoWindow()
  window.setProject(Project())
  window.build()
  window.show()
  return QApplication.exec()
