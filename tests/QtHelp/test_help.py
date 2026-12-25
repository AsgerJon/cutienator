"""
TestHelp keeps a collection of help in a folder of its own. By hand: Charon
leaves what works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest

from cutienator.QtCore import QStringList, QUrl, QVariant, QVersionNumber
from cutienator.QtHelp import QCompressedHelpInfo, QHelpEngine
from cutienator.QtHelp import QHelpEngineCore, QHelpFilterData
from cutienator.QtHelp import QHelpSearchEngine, QHelpSearchEngineCore
from cutienator.QtSql import QSqlDatabase
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder


class TestHelp(InFolder):
  """QHelpEngineCore, QHelpEngine, QHelpFilterEngine and the two that
  search."""

  @classmethod
  def setUpClass(cls) -> None:
    """The help shows itself in widgets, and lies in a database."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      raise unittest.SkipTest('this Qt has no driver for SQLite')

  def engine(self, name: str = 'a.qhc') -> QHelpEngineCore:
    """Gives one with a collection that can be written."""
    one = QHelpEngineCore('%s/%s' % (self.folder, name))
    one.setReadOnly(False)
    self.assertFalse(one.isReadOnly())
    self.assertTrue(one.setupData(), one.error())
    return one

  def test_collection(self) -> None:
    """A file that is made, copied, and holds no help yet."""
    told = []
    one = QHelpEngineCore('%s/a.qhc' % self.folder)
    one.setReadOnly(False)
    one.setupStarted.connect(lambda: told.append('started'))
    one.setupFinished.connect(lambda: told.append('finished'))
    self.assertTrue(one.setupData(), one.error())
    self.assertEqual(told, ['started', 'finished'])
    self.assertEqual(one.collectionFile(), '%s/a.qhc' % self.folder)
    self.assertTrue(os.path.isfile('a.qhc'))
    self.assertEqual([*one.registeredDocumentations()], [])
    self.assertTrue(one.copyCollectionFile('%s/b.qhc' % self.folder))
    self.assertTrue(os.path.isfile('b.qhc'))
    self.assertFalse(one.registerDocumentation('none.qch'))
    self.assertNotEqual(one.error(), '')
    self.assertFalse(one.unregisterDocumentation('no.such.space'))
    self.assertEqual(one.documentationFileName('no.such.space'), '')
    #  An address nobody knows comes back as it is, in C++ too.
    unknown = QUrl('qthelp://a/b')
    self.assertEqual(one.findFile(unknown), unknown)
    self.assertEqual(bytes(one.fileData(unknown)), b'')
    self.assertEqual(len(one.documentsForIdentifier('none')), 0)
    self.assertEqual(len(one.documentsForKeyword('none')), 0)
    self.assertEqual(QHelpEngineCore.namespaceName('none.qch'), '')

  def test_values(self) -> None:
    """Kept in the collection, also for the next one that opens it."""
    one = self.engine()
    self.assertTrue(one.setCustomValue('number', QVariant(5)))
    self.assertEqual(one.customValue('number').toInt()[0], 5)
    self.assertEqual(one.customValue('none', QVariant('x')).toString(), 'x')
    other = QHelpEngineCore('%s/a.qhc' % self.folder)
    self.assertTrue(other.setupData(), other.error())
    self.assertEqual(other.customValue('number').toInt()[0], 5)
    self.assertTrue(one.removeCustomValue('number'))
    self.assertFalse(one.customValue('number').isValid())
    one.setAutoSaveFilter(False)
    self.assertFalse(one.autoSaveFilter())
    one.setUsesFilterEngine(True)
    self.assertTrue(one.usesFilterEngine())

  def test_filters(self) -> None:
    """Which help is shown: named, chosen and removed."""
    filters, heard = self.engine().filterEngine(), []
    self.assertEqual([*filters.filters()], [])
    data = QHelpFilterData()
    data.setComponents(QStringList(['core']))
    data.setVersions([QVersionNumber(6, 12)])
    self.assertTrue(filters.setFilterData('mine', data))
    self.assertEqual([*filters.filters()], ['mine'])
    self.assertEqual(filters.filterData('mine'), data)
    filters.filterActivated.connect(heard.append)
    self.assertTrue(filters.setActiveFilter('mine'))
    self.assertEqual(filters.activeFilter(), 'mine')
    self.assertEqual(heard, ['mine'])
    self.assertEqual([*filters.availableComponents()], [])
    self.assertEqual(len(filters.availableVersions()), 0)
    self.assertEqual([*filters.namespacesForFilter('mine')], [])
    self.assertTrue(filters.removeFilter('mine'))
    self.assertEqual([*filters.filters()], [])

  def test_searched(self) -> None:
    """In a collection with nothing in it nothing is found."""
    one = self.engine()
    for kind in (QHelpSearchEngineCore, QHelpSearchEngine):
      search = kind(one)
      self.assertEqual(search.searchResultCount(), 0)
      self.assertEqual(len(search.searchResults(0, 5)), 0)

  def test_shown(self) -> None:
    """The engine with its widgets."""
    one = QHelpEngine('%s/a.qhc' % self.folder)
    one.setReadOnly(False)
    self.assertTrue(one.setupData(), one.error())
    self.assertEqual(one.contentModel().rowCount(), 0)
    self.assertIs(one.contentWidget().model(), one.contentModel())
    self.assertIs(one.indexWidget().model(), one.indexModel())
    self.assertEqual(one.searchEngine().searchResultCount(), 0)

  def test_file_of_help(self) -> None:
    """One that is none."""
    one = QCompressedHelpInfo.fromCompressedHelpFile('none.qch')
    self.assertTrue(one.isNull())
    self.assertEqual((one.namespaceName(), one.component()), ('', ''))
    self.assertTrue(QCompressedHelpInfo().version().isNull())
