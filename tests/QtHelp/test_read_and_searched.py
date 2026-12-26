"""
TestReadAndSearched writes a file of help, as 'qhelpgenerator' does, puts it
into a collection in a folder of its own, and reads, filters and searches
it. By hand: Charon leaves what works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import sys
import unittest
import zlib
from typing import Any, List

from cutienator.QtCore import QModelIndex, QMultiMap, QStringList
from cutienator.QtCore import QUrl, QVersionNumber
from cutienator.QtHelp import QCompressedHelpInfo, QHelpContentItem
from cutienator.QtHelp import QHelpEngine, QHelpEngineCore
from cutienator.QtHelp import QHelpFilterData, QHelpFilterEngine
from cutienator.QtHelp import QHelpFilterSettingsWidget, QHelpGlobal
from cutienator.QtHelp import QHelpLink, QHelpSearchEngine
from cutienator.QtHelp import QHelpSearchEngineCore, QHelpSearchQuery
from cutienator.QtSql import QSqlDatabase
from cutienator.QtWidgets import QApplication, QListWidget

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

TABLES = """CREATE TABLE NamespaceTable (Id INTEGER PRIMARY KEY, Name TEXT);
CREATE TABLE FilterAttributeTable (Id INTEGER PRIMARY KEY, Name TEXT);
CREATE TABLE FilterNameTable (Id INTEGER PRIMARY KEY, Name TEXT);
CREATE TABLE FilterTable (NameId INTEGER, FilterAttributeId INTEGER);
CREATE TABLE IndexTable (Id INTEGER PRIMARY KEY, Name TEXT, Identifier TEXT,
  NamespaceId INTEGER, FileId INTEGER, Anchor TEXT);
CREATE TABLE IndexFilterTable (FilterAttributeId INTEGER, IndexId INTEGER);
CREATE TABLE ContentsTable (Id INTEGER PRIMARY KEY, NamespaceId INTEGER,
  Data BLOB);
CREATE TABLE ContentsFilterTable (FilterAttributeId INTEGER,
  ContentsId INTEGER);
CREATE TABLE FileAttributeSetTable (Id INTEGER, FilterAttributeId INTEGER);
CREATE TABLE FileDataTable (Id INTEGER PRIMARY KEY, Data BLOB);
CREATE TABLE FileFilterTable (FilterAttributeId INTEGER, FileId INTEGER);
CREATE TABLE FileNameTable (FolderId INTEGER, Name TEXT, FileId INTEGER,
  Title TEXT);
CREATE TABLE FolderTable (Id INTEGER PRIMARY KEY, Name TEXT,
  NamespaceID INTEGER);
CREATE TABLE MetaDataTable (Name TEXT, Value BLOB);"""
SPACE, ROOT = 'org.hay.612', 'qthelp://org.hay.612/doc/'
PAGES = (
    ('a.html', 'Hay', b'<html><title>Hay</title><p>one needle</p></html>'),
    ('b.html', 'Straw', b'<html><title>Straw</title><p>nothing</p></html>'),
    ('c.css', '', b'p { color: red; }'))


def contents(*lines: Any) -> bytes:
  """Gives the tree of the contents as a QDataStream writes it: how deep,
  the file and the title of each line."""

  def words(text: str) -> bytes:
    """Gives a text as a QString is written."""
    data = text.encode('utf-16-be')
    return struct.pack('>I', len(data)) + data

  return b''.join(struct.pack('>i', deep) + words(file) + words(title)
                  for deep, file, title in lines)


class TestReadAndSearched(InFolder, KeptTest):
  """QHelpEngineCore, QHelpFilterEngine, QHelpContentItem, the widgets and
  the two that search."""

  @classmethod
  def setUpClass(cls) -> None:
    """The help shows itself in widgets, and lies in a database."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      raise unittest.SkipTest('this Qt has no driver for SQLite')

  def setUp(self) -> None:
    """The file of help, and the name of a collection."""
    super().setUp()
    try:
      import sqlite3
    except ImportError:
      raise unittest.SkipTest('this Python has no sqlite3') from None
    self.file = '%s/hay.qch' % self.folder
    self.collection = '%s/hay.qhc' % self.folder
    base = sqlite3.connect(self.file)
    base.executescript(TABLES)
    #  The page 'a' and the word on it are for 'alpha', 'b' is for 'beta'.
    for table, rows in (
        ('NamespaceTable', [(1, SPACE)]), ('FolderTable', [(1, 'doc', 1)]),
        ('FilterAttributeTable', [(1, 'alpha'), (2, 'beta')]),
        ('FilterNameTable', [(1, 'Alphas')]), ('FilterTable', [(1, 1)]),
        ('FileAttributeSetTable', [(1, 1), (2, 2)]),
        ('FileDataTable', [
            (at + 1, struct.pack('>I', len(data)) + zlib.compress(data))
            for at, (_, _, data) in enumerate(PAGES)]),
        ('FileNameTable', [(1, name, at + 1, title)
                           for at, (name, title, _) in enumerate(PAGES)]),
        ('FileFilterTable', [(1, 1), (2, 2), (1, 3), (2, 3)]),
        ('IndexTable', [(1, 'needle', 'id::needle', 1, 1, 'here'),
                        (2, 'needle', 'id::other', 1, 2, None),
                        (3, 'straw', 'id::straw', 1, 2, None)]),
        ('IndexFilterTable', [(1, 1), (2, 2), (2, 3)]),
        ('ContentsTable', [(1, 1, contents(
            (0, 'a.html', 'Hay'), (1, 'a.html#here', 'Needle'),
            (1, 'b.html', 'Straw')))]),
        ('ContentsFilterTable', [(1, 1), (2, 1)]),
        ('MetaDataTable', [('qchVersion', '1.0'), ('author', 'Asger'),
                           ('version', '6.1.2')])):
      base.executemany('INSERT INTO %s VALUES (%s)' % (
          table, ', '.join('?' * len(rows[0]))), rows)
    base.commit()
    base.close()

  def engine(self, kind: type = QHelpEngineCore, isNew: bool = True) -> Any:
    """Gives an engine whose collection has the file in it."""
    one = kind(self.collection)
    one.setReadOnly(False)
    one.setUsesFilterEngine(isNew)
    self.assertTrue(one.setupData(), one.error())
    self.assertTrue(one.registerDocumentation(self.file), one.error())
    self.assertEqual([*one.registeredDocumentations()], [SPACE])
    return one

  @staticmethod
  def links(given: Any) -> List[Any]:
    """Gives where the links lead, and what they are called."""
    return sorted((one.url.toString(), one.title) for one in given)

  def test_what_is_in_a_file(self) -> None:
    """Asked of the file alone, and as a value."""
    self.assertEqual(QHelpEngineCore.namespaceName(self.file), SPACE)
    self.assertEqual(QHelpEngineCore.metaData(
        self.file, 'author').toString(), 'Asger')
    self.assertFalse(QHelpEngineCore.metaData(self.file, 'none').isValid())
    one = QCompressedHelpInfo.fromCompressedHelpFile(self.file)
    two = QCompressedHelpInfo(one)
    for each in (one, two):
      self.assertFalse(each.isNull())
      self.assertEqual((each.namespaceName(), each.component()),
                       (SPACE, 'doc'))
      self.assertEqual(each.version(), QVersionNumber(6, 1, 2))
    none = QCompressedHelpInfo()
    none.swap(one)
    self.assertEqual(none.namespaceName(), SPACE)
    self.assertTrue(one.isNull())
    self.assertFalse(two.isNull())

  def test_pages(self) -> None:
    """The files of the help, by their kind and by a filter."""
    one = self.engine()
    self.assertEqual(
        bytes(one.fileData(QUrl(ROOT + 'a.html'))), PAGES[0][2])
    names = [ROOT + name for name in ('a.html', 'b.html', 'c.css')]
    self.assertEqual(sorted(each.toString() for each in one.files(
        SPACE, '')), names)
    self.assertEqual([each.toString() for each in one.files(
        SPACE, '', 'css')], names[2:])
    #  The older way: by the attributes of a file.
    for words, wanted in ((['alpha'], [names[0], names[2]]),
                          (['beta'], names[1:]), ([], names)):
      with self.subTest(words=words):
        self.assertEqual(sorted(each.toString() for each in one.files(
            SPACE, QStringList(words))), wanted)
    self.assertEqual([each.toString() for each in one.files(
        SPACE, QStringList(['beta']), 'html')], names[1:2])

  def test_words(self) -> None:
    """Where a word and a name are explained, for all and for a filter."""
    one = self.engine()
    here, there = (ROOT + 'a.html#here', 'Hay'), (ROOT + 'b.html', 'Straw')
    self.assertEqual(
        self.links(one.documentsForIdentifier('id::needle')), [here])
    self.assertEqual(
        self.links(one.documentsForKeyword('needle')), [here, there])
    data = QHelpFilterData()
    data.setComponents(QStringList(['other']))
    self.assertTrue(one.filterEngine().setFilterData('Others', data))
    data.setComponents(QStringList(['doc']))
    self.assertTrue(one.filterEngine().setFilterData('Mine', data))
    for name, wanted in (('Others', []), ('Mine', [here]), ('', [here])):
      with self.subTest(name=name):
        self.assertEqual(self.links(one.documentsForIdentifier(
            'id::needle', name)), wanted)
        self.assertEqual(self.links(one.documentsForKeyword(
            'needle', name)), wanted + [there] if wanted else [])

  def test_older_filters(self) -> None:
    """Names for some attributes: of the file, and of the program."""
    one = self.engine(isNew=False)
    self.assertEqual([*one.customFilters()], ['Alphas'])
    self.assertEqual(sorted(one.filterAttributes()), ['alpha', 'beta'])
    self.assertEqual([*one.filterAttributes('Alphas')], ['alpha'])
    self.assertEqual(sorted(
        [*each] for each in one.filterAttributeSets(SPACE)),
        [['alpha'], ['beta']])
    self.assertTrue(one.addCustomFilter('Betas', QStringList(['beta'])))
    self.assertEqual(sorted(one.customFilters()), ['Alphas', 'Betas'])
    self.assertEqual([*one.filterAttributes('Betas')], ['beta'])
    one.setCurrentFilter('Betas')
    self.assertEqual(
        self.links(one.documentsForKeyword('needle')),
        [(ROOT + 'b.html', 'Straw')])
    self.assertTrue(one.removeCustomFilter('Betas'))
    self.assertEqual([*one.customFilters()], ['Alphas'])
    self.assertFalse(one.removeCustomFilter('Betas'))

  def test_newer_filters(self) -> None:
    """What the engine of the filters knows of the help."""
    one = self.engine()
    filters = one.filterEngine()
    parts = filters.namespaceToComponent()
    self.assertEqual({key: parts[key] for key in parts}, {SPACE: 'doc'})
    versions = filters.namespaceToVersion()
    self.assertEqual({key: versions[key] for key in versions},
                     {SPACE: QVersionNumber(6, 1, 2)})
    self.assertEqual(sorted(filters.indices()), ['needle', 'straw'])
    data = QHelpFilterData()
    data.setComponents(QStringList(['other']))
    self.assertTrue(filters.setFilterData('Others', data))
    self.assertEqual([*filters.indices('Others')], [])
    self.assertEqual(sorted(filters.indices('')), ['needle', 'straw'])
    #  One a program makes has no collection to read, until Qt gives it one.
    own = QHelpFilterEngine(one)
    self.assertIs(own.parent(), one)
    self.assertEqual([*own.filters()], [])

  def test_filters_in_a_widget(self) -> None:
    """What was read from one collection is written into another."""
    first = self.engine().filterEngine()
    data = QHelpFilterData()
    data.setComponents(QStringList(['doc']))
    self.assertTrue(first.setFilterData('Mine', data))
    other = QHelpEngineCore('%s/other.qhc' % self.folder)
    other.setReadOnly(False)
    self.assertTrue(other.setupData(), other.error())
    widget = QHelpFilterSettingsWidget()
    widget.setAvailableComponents(QStringList(['doc', 'other']))
    widget.readSettings(first)
    rows = widget.findChildren(QListWidget)[0]
    self.assertIn('Mine', [rows.item(at).text()
                           for at in range(rows.count())])
    self.assertEqual([*other.filterEngine().filters()], [])
    self.assertTrue(widget.applySettings(other.filterEngine()))
    self.assertEqual([*other.filterEngine().filters()], ['Mine'])
    self.assertEqual(other.filterEngine().filterData('Mine'), data)

  def test_contents(self) -> None:
    """The tree of the pages, and the widget it is shown in."""
    one = self.engine(QHelpEngine)
    model, view = one.contentModel(), one.contentWidget()
    model.createContentsForCurrentFilter()
    self.until(lambda: model.rowCount() == 1)
    top = model.contentItemAt(model.index(0, 0))
    self.assertIsInstance(top, QHelpContentItem)
    self.assertEqual((top.title(), top.url().toString(), top.childCount()),
                     ('Hay', ROOT + 'a.html', 2))
    parts = [top.child(at) for at in range(2)]
    self.assertEqual([each.title() for each in parts], ['Needle', 'Straw'])
    self.assertEqual([each.row() for each in parts], [0, 1])
    self.assertEqual([top.childPosition(each) for each in parts], [0, 1])
    self.assertEqual(top.childPosition(top), -1)
    self.assertEqual(parts[1].parent().title(), 'Hay')
    self.assertIsNone(top.child(2))
    self.assertEqual(parts[1].url(), QUrl(ROOT + 'b.html'))
    heard = []
    view.linkActivated.connect(lambda url: heard.append(url.toString()))
    index = view.indexOf(QUrl(ROOT + 'b.html'))
    self.assertEqual(index, model.index(1, 0, model.index(0, 0)))
    view.activated.emit(index)
    self.assertEqual(heard, [ROOT + 'b.html'])
    view.linkActivated.emit(QUrl('far:away'))
    self.assertEqual(heard[1:], ['far:away'])

  def test_index(self) -> None:
    """The words of the help, and the widget they are shown in."""
    one = self.engine(QHelpEngine)
    model, view, heard = one.indexModel(), one.indexWidget(), []
    model.createIndexForCurrentFilter()
    self.until(lambda: model.rowCount(QModelIndex()) == 2)
    for name in ('linkActivated', 'linksActivated', 'documentActivated',
                 'documentsActivated'):
      getattr(view, name).connect(
          lambda what, word, name=name: heard.append((name, what, word)))
    for row, word in enumerate(('needle', 'straw')):
      del heard[:]
      view.activated.emit(model.index(row, 0))
      names = ['documentsActivated', 'linksActivated'] if not row else [
          'documentActivated', 'linkActivated']
      self.assertEqual([(name, said) for name, _, said in heard],
                       [(name, word) for name in names])
      if row:
        self.assertEqual(heard[0][1].url, QUrl(ROOT + 'b.html'))
        self.assertEqual(heard[1][1], QUrl(ROOT + 'b.html'))
      else:
        self.assertEqual(len(heard[0][1]), 2)
        self.assertEqual({*heard[1][1].keys()}, {'Hay', 'Straw'})
    #  What a program tells itself comes out as it went in.
    link, links = QHelpLink(), QMultiMap[str, QUrl]()
    link.url, link.title = QUrl('far:away'), 'Far'
    links.insert('Far', link.url)
    del heard[:]
    view.linkActivated.emit(link.url, 'a')
    view.linksActivated.emit(links, 'b')
    view.documentActivated.emit(link, 'c')
    view.documentsActivated.emit([link, link], 'd')
    self.assertEqual([word for _, _, word in heard], ['a', 'b', 'c', 'd'])
    self.assertEqual(heard[0][1], link.url)
    self.assertEqual([*heard[1][1].values('Far')], [link.url])
    self.assertEqual(heard[2][1].title, 'Far')
    self.assertEqual([each.title for each in heard[3][1]], ['Far', 'Far'])

  def test_searched(self) -> None:
    """The pages are read once, and then a word is found in one of them."""
    engine = self.engine()
    for kind in (QHelpSearchEngineCore, QHelpSearchEngine):
      with self.subTest(kind=kind.__name__):
        one, heard = kind(engine), []

        def listen(name: str) -> None:
          """Notes that a signal came."""
          getattr(one, name).connect(
              lambda *args: heard.append((name, *args)))

        for name in ('indexingStarted', 'indexingFinished',
                     'searchingStarted', 'searchingFinished'):
          listen(name)
        one.reindexDocumentation()
        self.until(lambda: ('indexingFinished',) in heard)
        self.assertIn(('indexingStarted',), heard)
        for word, count in (('needle', 1), ('nowhere', 0)):
          del heard[:]
          one.search(word)
          self.until(lambda: any(
              each[0] == 'searchingFinished' for each in heard))
          self.assertIn(('searchingStarted',), heard)
          self.assertEqual(one.searchInput(), word)
          self.assertEqual(one.searchResultCount(), count)
        one.search('needle')
        self.until(lambda: one.searchResultCount() == 1)
        found = one.searchResults(0, 5)[0]
        self.assertEqual(found.title(), 'Hay')
        self.assertEqual(found.url(), QUrl(ROOT + 'a.html'))
        self.assertIn('needle', found.snippet())
        if kind is QHelpSearchEngine:
          self.assertEqual(one.hitsCount(), 1)
          self.assertEqual(one.hitCount(), 1)
          field = QHelpSearchQuery.FieldName.DEFAULT
          del heard[:]
          one.search([QHelpSearchQuery(field, QStringList(['nothing']))])
          self.until(lambda: one.searchInput() == 'nothing' and heard[1:])
          self.assertEqual([[*each.wordList] for each in one.query()],
                           [['nothing']])
        #  What is broken off comes to an end, and says so.
        del heard[:]
        one.scheduleIndexDocumentation()
        self.until(lambda: ('indexingStarted',) in heard)
        one.cancelIndexing()
        self.until(lambda: ('indexingFinished',) in heard)
        #  A search that had not begun yet says nothing; the next one goes
        #  on as if there had been none.
        del heard[:]
        one.search('needle')
        one.cancelSearching()
        one.search('nowhere')
        self.until(lambda: [each[0] for each in heard][-2:] == [
            'searchingStarted', 'searchingFinished'])
        self.assertEqual(one.searchResultCount(), 0)
        self.told(one, kind is QHelpSearchEngine)

  def told(self, one: Any, hasCount: bool) -> None:
    """Has a program tell each signal itself."""
    heard = []  # type: List[Any]
    for name, args in (
        ('indexingStarted', ()), ('indexingFinished', ()),
        ('searchingStarted', ()),
        ('searchingFinished', (7,) if hasCount else ())):
      del heard[:]
      getattr(one, name).connect(lambda *given: heard.append(given))
      getattr(one, name).emit(*args)
      self.assertEqual(heard, [args])

  def test_names_of_connections(self) -> None:
    """Each is another one, whoever asks."""
    names = [QHelpGlobal.uniquifyConnectionName('hay', 5)
             for _ in range(3)]
    first = int(names[0].rpartition('-')[2])
    for at, name in enumerate(names):
      self.assertTrue(name.startswith('hay-'))
      self.assertEqual(int(name.rpartition('-')[2]), first + at)
