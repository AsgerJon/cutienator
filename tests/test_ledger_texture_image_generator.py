"""
TestLedgerTextureImageGenerator tests a texture image and its generator
made from Python, written by hand on 2026-12-20 (rows 8 and 9 of the
remaining ledger, P47): a class of a program built on
Qt3DRender.QAbstractTextureImage writes 'dataGenerator', and one built on
Qt3DRender.QTextureImageDataGenerator writes '__call__', 'id' and
'__eq__'. Qt calls them from C++; the tests call through the same rituals
Qt's C++ does. Qt holds a generator by a shared pointer: it lives until Qt
lets go of its last copy, whether the program holds it or not. The checks
that make an object stand on the target file of Qt3DRender and on Qt3D:
where either is missing they are skipped, saying so. What each test
expects was first seen with Qt 6.12.0, on gcheap.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import weakref
from typing import Any, Callable, List

from worktoy.work_test import BaseTest

PART = 'Qt3DRender'
IMAGE_TAG = ('Qt3DRender_QAbstractTextureImage__qsp_Qt3DRender_QTextureIm'
             'ageDataGenerator')
DATA_TAG = ('Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextur'
            'eImageData')
SEEN = []  # type: List[Any]


def _classes() -> Any:
  """The generator and the image of a program, made once."""
  from cutienator.QtCore import QByteArray
  from cutienator.Qt3DRender import (
    QAbstractTextureImage, QTextureImageData, QTextureImageDataGenerator)
  if 'Gen' in _classes.__dict__:
    return _classes.Gen, _classes.Image

  class Gen(QTextureImageDataGenerator):
    """Gives an image of a width of its own."""

    def __init__(self, width: int) -> None:
      """The width of what it gives."""
      super().__init__()
      self.width = width

    def __call__(self) -> Any:
      """A QTextureImageData of the width, two high, four bytes a point:
      one with fewer is no picture (P290)."""
      SEEN.append(('called', self.width))
      data = QTextureImageData()
      data.setWidth(self.width)
      data.setHeight(2)
      data.setData(QByteArray(bytes(2 * 4 * self.width)), 4, False)
      return data

    def __eq__(self, other: Any) -> bool:
      """Equal where the widths are."""
      return isinstance(other, Gen) and other.width == self.width

    __hash__ = object.__hash__

    def id(self) -> int:
      """One number for the class, as QT3D_FUNCTOR gives."""
      return id(Gen)

  class Image(QAbstractTextureImage):
    """Gives a new generator at each ask, as C++ programs do."""

    def __init__(self, width: int) -> None:
      """The width of the generators it gives."""
      super().__init__()
      self.width = width

    def dataGenerator(self) -> Any:
      """A new generator."""
      return Gen(self.width)

  _classes.Gen, _classes.Image = Gen, Image
  return Gen, Image


class TestLedgerTextureImageGenerator(BaseTest):
  """A texture image and its generator made from Python."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    from cutienator.QtCore import QCoreApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    library this machine has not."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('stands on what this machine has not: %s'
                    % str(missing)[:160])

  def _made(self, width: int) -> Any:
    """An image of the program, made in C++, or the test skipped."""
    _, Image = self._orSkip(_classes)
    return self._orSkip(lambda: Image(width))

  @staticmethod
  def _ask(image: Any) -> int:
    """What Qt does: asks the image for its generator, through C++; gives
    the address of Qt's copy of the shared pointer."""
    return image.uglySide.call(
        'ritual_ZNK10Qt3DRender21QAbstractTextureImage13dataGeneratorEv')

  @staticmethod
  def _pointee(held: int) -> Any:
    """The address of the generator a copy of the pointer shares."""
    from cutienator.occult import Rituals
    return Rituals.callFrom(PART, 'ritual_get_%s' % IMAGE_TAG, held)

  @staticmethod
  def _generate(address: int) -> Any:
    """What Qt's thread does: calls the generator through C++; gives the
    width and height of what it made, or None."""
    from cutienator.occult import Rituals
    from cutienator.Qt3DRender import QTextureImageData
    held = Rituals.callFrom(
        PART, 'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorclEv',
        address)
    data = QTextureImageData._cuteShared(held, PART, DATA_TAG)
    return None if data is None else (data.width(), data.height())

  @staticmethod
  def _drop(held: int) -> None:
    """Qt lets go of its copy."""
    from cutienator.occult import Rituals
    Rituals.callFrom(PART, 'ritual_drop_%s' % IMAGE_TAG, held)

  @staticmethod
  def _kept() -> Any:
    """The generators Qt holds, under their addresses."""
    from cutienator.Qt3DRender import QTextureImageDataGenerator
    return QTextureImageDataGenerator.__kept_generators__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_rituals_are_written_and_named(self) -> None:
    """The constructors and the five rituals of the shared generator are
    in the ritual files and their sigil files, and the class files name
    them."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'Qt3DRenderRituals')
    names = {
        'qt3_d_render__q_texture_image_data_generator': (
            'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorC1Ev',
            'ritual_cute_generator_set_gone', 'ritual_cute_generator_weak',
            'ritual_cute_generator_strong',
            'ritual_cute_generator_weak_drop'),
        'qt3_d_render__q_abstract_texture_image': (
            'ritual_ZN10Qt3DRender21QAbstractTextureImageC1EPN8Qt3DCore5QNo'
            'deE',),
    }
    for stem, rituals in names.items():
      with open(os.path.join(folder, stem + '.cpp')) as file:
        cpp = file.read()
      with open(os.path.join(folder, stem + '.json')) as file:
        sigils = file.read()
      for name in rituals:
        self.assertIn('%s(' % name, cpp)
        self.assertIn('"%s"' % name, sigils)
    stems = ('_q_texture_image_data_generator', '_q_abstract_texture_image')
    for stem, rituals in zip(stems, names.values()):
      with open(os.path.join(package, 'Qt3DRender', stem + '.py')) as file:
        text = file.read()
      for name in rituals:
        self.assertIn("'%s'" % name, text.replace("'\n        '", ''))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QT ASKS THE IMAGE AND CALLS THE GENERATOR  # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_qt_calls_a_generator_the_program_holds_not(self) -> None:
    """Qt asks the image, which makes a new generator, and calls that,
    though the program holds nothing of it."""
    image = self._made(5)
    held = self._ask(image)
    gc.collect()
    self.assertEqual(self._generate(self._pointee(held)), (5, 2))
    self._drop(held)

  def test_qt_compares_two_generators(self) -> None:
    """Qt compares generators by what the program wrote as '__eq__'."""
    from cutienator.occult import Rituals
    image = self._made(6)
    first, second = self._ask(image), self._ask(image)
    other = self._ask(self._made(7))
    compare = 'ritual_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_'
    pointee = self._pointee
    same = Rituals.callFrom(PART, compare, pointee(first), pointee(second))
    differ = Rituals.callFrom(PART, compare, pointee(first), pointee(other))
    self.assertEqual((same, differ), (True, False))
    for held in (first, second, other):
      self._drop(held)

  def test_a_generator_goes_with_qt_s_last_copy(self) -> None:
    """Qt lets go of its last copy: the generator goes, and the cute
    object of the program with it."""
    image = self._made(8)
    held = self._ask(image)
    watched = weakref.ref(self._kept()[self._pointee(held)][0])
    self._drop(held)
    last = self._ask(self._made(9))
    gc.collect()
    self.assertIsNone(watched())
    self._drop(last)

  def test_a_generator_qt_let_go_of_is_gone(self) -> None:
    """The program holds a generator Qt let go of: it is gone, and
    handing it to Qt again raises RuntimeError."""
    Gen, Image = self._orSkip(_classes)
    image = self._made(3)
    image.dataGenerator = lambda: kept
    kept = Gen(3)
    first = self._ask(image)
    second = self._ask(image)
    self.assertEqual(self._pointee(first), self._pointee(second))
    self._drop(first)
    self._drop(second)
    last = self._ask(self._made(1))
    self.assertTrue(kept.uglySide.isEmptied())
    with self.assertRaises(RuntimeError):
      self._ask(image)
    self._drop(last)

  def test_an_image_giving_none(self) -> None:
    """An image may give None: Qt gets a pointer to no generator."""
    image = self._made(1)
    image.dataGenerator = lambda: None
    self.assertIsNone(self._pointee(self._ask(image)))

  def test_an_image_giving_no_generator(self) -> None:
    """An image giving what is no generator: TypeError, as the ritual Qt
    was asked in returns."""
    image = self._made(1)
    image.dataGenerator = lambda: 5
    with self.assertRaises(TypeError):
      self._ask(image)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE CLASSES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_abstract_methods_are_required(self) -> None:
    """A generator that leaves 'id' unwritten is refused."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.Qt3DRender import QTextureImageDataGenerator

    class Half(QTextureImageDataGenerator):
      """Writes '__call__' alone."""

      def __call__(self) -> None:
        """Nothing."""
        return None

    with self.assertRaises(MissingImplementation):
      Half()

  def test_the_program_calls_its_generator(self) -> None:
    """The program calls its generator itself; the cute class's own
    '__call__' on it says Qt has none."""
    from cutienator.Qt3DRender import QTextureImageDataGenerator
    Gen, _ = self._orSkip(_classes)
    gen = Gen(2)
    self._orSkip(lambda: gen.uglySide)
    self.assertEqual(gen().width(), 2)
    with self.assertRaises(NotImplementedError):
      QTextureImageDataGenerator.__call__(gen)
