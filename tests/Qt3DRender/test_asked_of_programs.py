"""
TestAskedOfPrograms asks what Qt3D asks of the classes a program writes for
it, through C++: who makes the other half of a node, what a functor is, who
hears of a value, who paints a picture. By hand: Charon has no object of a
class that is all abstract.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QObject, QVariant
from cutienator.QtGui import QColor, QGuiApplication, QImage, QPainter

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts, written
from tests.charon_test import CharonTest

for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DAnimation'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.Qt3DAnimation import QAnimationCallback
from cutienator.Qt3DCore import QAbstractFunctor, QBackendNode
from cutienator.Qt3DCore import QBackendNodeMapper, QNodeId
from cutienator.Qt3DRender import PropertyReaderInterface
from cutienator.Qt3DRender import QPaintedTextureImage


def same(one: Any) -> Any:
  """Gives what is compared of a thing: the number of a node, what is in a
  value, and all else as it is."""
  if isinstance(one, QNodeId):
    return one.id()
  if isinstance(one, QVariant):
    return one.value()
  return one


class TestAskedOfPrograms(AskedThroughQt, CharonTest):
  """QBackendNodeMapper, QAbstractFunctor, QAnimationCallback,
  PropertyReaderInterface, QPaintedTextureImage and two plugins."""

  @classmethod
  def setUpClass(cls) -> None:
    """A picture needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_other_half(self) -> None:
    """Who keeps the other halves of nodes is handed the number of the
    node, and gives the very half it made."""
    first, second = QNodeId.createId(), QNodeId.createId()
    self.assertNotEqual(first.id(), second.id())
    half = QBackendNode()
    self.assertAsked(
        QBackendNodeMapper, ('create', (first,), half),
        ('get', (second,), half), ('get', (first,), None),
        ('create', (second,), None), ('destroy', (second,), None),
        look=same)

  def test_functor(self) -> None:
    """A functor says by a number of what class it is, as wide as an
    address; a program makes none that says nothing."""
    self.assertAsked(QAbstractFunctor, ('id', (), 5), ('id', (), -3),
                     ('id', (), sys.maxsize))
    for base in (QAbstractFunctor, PropertyReaderInterface,
                 QBackendNodeMapper):
      with self.subTest(base=base.__name__):
        with self.assertRaises(Exception) as caught:
          base()
        self.assertEqual(
            type(caught.exception).__name__, 'MissingImplementation')

  def test_values(self) -> None:
    """Who hears of a value of an animation, and who reads one for the
    shaders."""
    self.assertAsked(
        QAnimationCallback, ('valueChanged', (QVariant(1.5),), None),
        ('valueChanged', (QVariant('needle'),), None), look=same)
    self.assertAsked(
        PropertyReaderInterface,
        ('readProperty', (QVariant(21),), QVariant(42)),
        ('readProperty', (QVariant('hay'),), QVariant('stack')), look=same)

  def test_painted(self) -> None:
    """Who paints a picture is handed the painter, and paints with it."""

    def paint(painter: QPainter) -> None:
      """Paints one dot."""
      seen.append(painter)
      painter.fillRect(1, 0, 1, 1, QColor(0, 255, 0))

    seen, picture = [], QImage(2, 1, QImage.Format.Format_RGB32)
    picture.fill(QColor(255, 0, 0))
    painter = QPainter(picture)
    with asQts(written(QPaintedTextureImage, paint=paint)()) as one:
      QPaintedTextureImage.paint(one, painter)
    painter.end()
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0], painter)
    self.assertEqual([picture.pixelColor(at, 0).name() for at in (0, 1)],
                     ['#ff0000', '#00ff00'])

  def test_plugins(self) -> None:
    """The two plugins of Qt3D for QML do nothing when they are asked for
    their types: their library has told of them as it was loaded. Whoever
    is asked is the same as before."""
    for part, name in (
        ('Qt3DQuickRender', 'Qt3DQuick3DRenderPlugin'),
        ('Qt3DQuickScene2D', 'QtQuickScene2DPlugin')):
      with self.subTest(name=name):
        if part not in Rituals.getInstalledParts():
          self.skipTest('%s is not installed here' % part)
        base = getattr(importlib.import_module('cutienator.' + part), name)
        parent = QObject()
        one = base(parent)
        self.takeForQts(one)
        for word in ('Qt3D.Render', None):
          self.assertIsNone(one.registerTypes(word))
        self.assertIs(one.parent(), parent)
        self.assertEqual(one.metaObject().className(), name)
        #  One a program has built on it is told for which name.
        self.assertAsked(base, ('registerTypes', ('Qt3D.Render',), None))
