"""
QPlatformCamera stands in for the class 'QPlatformCamera' of Qt, which has no
cute class yet.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformcamera_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlatformCamera to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from ..cute import UnsupportedMeta


class QPlatformCamera(metaclass=UnsupportedMeta):
  """
  Qt's class 'QPlatformCamera' of QtMultimedia: cutienator ships no ritual
  file of it (QtMultimediaRituals/q_platform_camera.cpp)
  """

  #  The class of Qt this class stands in for.
  __qt_class__ = 'QPlatformCamera'
