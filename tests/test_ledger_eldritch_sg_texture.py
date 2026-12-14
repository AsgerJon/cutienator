"""
TestLedgerEldritchSGTexture tests the three functions of QSGTexture that
Qt calls and that take or give the eldritch QRhi, QRhiTexture and
QRhiResourceUpdateBatch, written by hand on 2026-12-14 (the ledger's row
16 and P95): 'rhiTexture', 'removedFromAtlas' and
'commitTextureOperations'. A class of a program built on QSGTexture
writes them, and Qt's calls, made here through the rituals, reach it.
They run against the real target files of QtGui and QtQuick, with a QRhi
of the Null backend, which needs no graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestLedgerEldritchSGTexture(BaseTest):
  """The functions of QSGTexture that name eldritch classes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a QRhi of the Null backend."""
    from cutienator.QtGui import QRhi
    cls.app = _app()
    cls.rhi = QRhi.create(QRhi.Implementation.Null, None)

  @classmethod
  def tearDownClass(cls) -> None:
    """Lets go of the QRhi before the application."""
    cls.rhi = None

  @staticmethod
  def _plainClass() -> type:
    """Gives a class of a program built on QSGTexture that writes what
    Qt leaves open and nothing else."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QSGTexture

    class Plain(QSGTexture):
      """A texture of a program."""

      def comparisonKey(self) -> int:
        """Seven."""
        return 7

      def textureSize(self) -> Any:
        """Four by four."""
        return QSize(4, 4)

      def hasAlphaChannel(self) -> bool:
        """It has one."""
        return True

      def hasMipmaps(self) -> bool:
        """It has none."""
        return False

    return Plain

  def _call(self, name: str, *args: Any) -> Any:
    """Runs one ritual of QtQuick, as Qt calls the function itself."""
    from cutienator.occult import Rituals
    return Rituals.callFrom('QtQuick', name, *args)

  def test_qt_gets_the_texture_of_a_program(self) -> None:
    """Qt's call of 'rhiTexture' gets the QRhiTexture a class of a
    program gives; Qt's own gives none."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    Plain = self._plainClass()
    texture = self.rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(4, 4))

    class Mine(Plain):
      """A texture of a program that draws with a QRhiTexture."""

      def rhiTexture(self) -> Any:
        """The QRhiTexture of the test."""
        return texture

    mine, plain = Mine(), Plain()
    self.assertIs(mine.rhiTexture(), texture)
    self.assertEqual(
        self._call('ritual_cute_sg_texture_rhi_texture',
                   mine.uglySide.getAddress()),
        texture.uglySide.getAddress())
    self.assertIsNone(plain.rhiTexture())
    self.assertFalse(self._call(
        'ritual_cute_sg_texture_rhi_texture', plain.uglySide.getAddress()))
    texture.deleteLater()

  def test_qt_hands_in_the_rhi_and_the_batch(self) -> None:
    """Qt's calls of 'removedFromAtlas' and 'commitTextureOperations'
    reach a class of a program with the cute QRhi and batch standing
    for the ones Qt handed in."""
    Plain = self._plainClass()
    seen = []  # type: List[Any]

    class Mine(Plain):
      """A texture of a program that notes what Qt hands it."""

      def removedFromAtlas(self, resourceUpdates: Any = None) -> Any:
        """Notes the batch and gives itself."""
        seen.append(('removed', resourceUpdates))
        return self

      def commitTextureOperations(
          self, rhi: Any, resourceUpdates: Any) -> None:
        """Notes the QRhi and the batch."""
        seen.append(('commit', rhi, resourceUpdates))

    mine = Mine()
    address = mine.uglySide.getAddress()
    batch = self.rhi.nextResourceUpdateBatch()
    given = self._call(
        'ritual_cute_sg_texture_removed_from_atlas', address,
        batch.uglySide.getAddress())
    self.assertEqual(given, address)
    self.assertEqual(seen[-1][0], 'removed')
    self.assertIs(seen[-1][1], batch)
    self.assertIsNone(self._call(
        'ritual_cute_sg_texture_commit_texture_operations', address,
        self.rhi.uglySide.getAddress(), batch.uglySide.getAddress()))
    self.assertEqual(seen[-1][0], 'commit')
    self.assertIs(seen[-1][1], self.rhi)
    self.assertIs(seen[-1][2], batch)
    batch.release()

  def test_qts_own_do_nothing(self) -> None:
    """On a class of a program that writes none of the three, Qt's own
    run: no texture, no texture out of an atlas, nothing committed."""
    Plain = self._plainClass()
    plain = Plain()
    batch = self.rhi.nextResourceUpdateBatch()
    self.assertIsNone(plain.rhiTexture())
    self.assertIsNone(plain.removedFromAtlas())
    self.assertIsNone(plain.removedFromAtlas(None))
    self.assertIsNone(plain.removedFromAtlas(batch))
    self.assertIsNone(plain.commitTextureOperations(self.rhi, batch))
    batch.release()

  def test_nothing_is_left_out_any_more(self) -> None:
    """QSGTexture and QSurface leave no function Qt calls to Qt alone,
    and each of the three has its key."""
    from cutienator.QtGui import QSurface
    from cutienator.QtQuick import QSGTexture
    self.assertEqual(QSGTexture.__virtual_left_out__, {})
    self.assertEqual(QSurface.__virtual_left_out__, {})
    for name in ('rhiTexture', 'removedFromAtlas',
                 'commitTextureOperations'):
      self.assertIn(name, QSGTexture.__virtual_functions__)
    self.assertIn('surfaceHandle', QSurface.__virtual_functions__)
