"""
Qt's function 'QtAudio::convertVolume', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals
from . import VolumeScale


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(float, VolumeScale, VolumeScale)
  def convertVolume(
      volume: float,
      from_: VolumeScale,
      to: VolumeScale,
  ) -> float:
    """
    Calls Qt's 'float QtAudio::convertVolume(float volume, VolumeScale from,
    VolumeScale to)': the same loudness on another scale. What a slider shows
    sounds even on the logarithmic scale, where 'setVolume' of a QAudioOutput
    takes the linear one: 'convertVolume(slider.value() / 100,
    QAudio.LogarithmicVolumeScale, QAudio.LinearVolumeScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtaudio.html#convertVolume

    Parameters
    ----------

    volume : float
      From 0 to 1; on the decibel scale 0 is the loudest and silence is at
      -200.

    from_ : VolumeScale
      The scale it is on. C++ names it 'from', which is a word of Python's
      own. Passed on as its number.

    to : VolumeScale
      The scale wanted. Passed on as its number.

    Returns
    -------

    float
      The volume on that scale.
    """
    #  float QtAudio::convertVolume(float volume, VolumeScale from,
    #      VolumeScale to)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_cute_convert_volume',
        volume, from_.value, to.value,
    )


convertVolume = _Function.convertVolume
