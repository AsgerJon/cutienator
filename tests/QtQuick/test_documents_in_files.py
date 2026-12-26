"""
TestDocumentsInFiles has the text of a TextEdit read from files and written
to them. By hand: it works on files, and only an item of QML has such a
document.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QUrl
from cutienator.QtGui import QGuiApplication, QTextCursor, QTextDocument
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuick import QQuickTextDocument

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

EDIT = b'import QtQuick\nTextEdit { width: 90; textFormat: TextEdit.%s }\n'
STATE = QQuickTextDocument.Status


class TestDocumentsInFiles(KeptTest, InFolder):
  """QQuickTextDocument."""

  @classmethod
  def setUpClass(cls) -> None:
    """Text needs an application."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def document(self, kind: bytes = b'AutoText') -> QQuickTextDocument:
    """Gives the document of a new item, and notes what it tells of."""
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(
        QByteArray(EDIT % kind), QUrl.fromLocalFile(self.folder + '/a.qml'))
    self.assertEqual(self.component.errorString(), '')
    self.item = self.component.create()
    one = QQuickTextDocument(self.item)
    self.told, self.states = [], []  # type: Any
    for name in ('source', 'modified', 'errorString', 'textDocument'):
      getattr(one, '%sChanged' % name).connect(
          lambda name=name: self.told.append(name))
    one.statusChanged.connect(lambda: self.states.append(one.status()))
    return one

  def place(self, name: str) -> QUrl:
    """Gives where a file of this test lies."""
    return QUrl.fromLocalFile('%s/%s' % (self.folder, name))

  def test_read(self) -> None:
    """A file is read as the kind it is."""
    self.write('hay.html', b'<p>a <b>needle</b></p>')
    self.write('hay.txt', b'a <b>needle</b>')
    self.write('hay.md', b'a **needle**\n')
    for name, wanted in (('hay.html', 'a needle'), ('hay.md', 'a needle'),
                         ('hay.txt', 'a <b>needle</b>')):
      with self.subTest(name=name):
        one = self.document()
        self.assertEqual(one.status(), STATE.Null)
        self.assertTrue(one.source().isEmpty())
        one.setSource(self.place(name))
        self.assertEqual(one.source(), self.place(name))
        self.assertEqual(self.states, [STATE.Loading, STATE.Loaded])
        self.assertEqual(one.status(), STATE.Loaded)
        self.assertEqual(one.errorString(), '')
        self.assertEqual(one.textDocument().toPlainText(), wanted)
        self.assertFalse(one.isModified())
        self.assertIn('source', self.told)

  def test_modified(self) -> None:
    """What was written into it is not lost for another file."""
    self.write('one.txt', b'one')
    self.write('two.txt', b'two')
    one = self.document(b'PlainText')
    one.setSource(self.place('one.txt'))
    del self.told[:], self.states[:]
    QTextCursor(one.textDocument()).insertText('no')
    self.assertTrue(one.isModified())
    self.assertEqual(self.told, ['modified'])
    one.setSource(self.place('two.txt'))
    self.assertEqual(one.source(), self.place('one.txt'))
    self.assertEqual(self.states, [])
    one.setModified(False)
    self.assertFalse(one.isModified())
    self.assertEqual(self.told, ['modified', 'modified'])
    one.setSource(self.place('two.txt'))
    self.assertEqual(one.source(), self.place('two.txt'))
    self.assertEqual(one.textDocument().toPlainText(), 'two')

  def test_saved(self) -> None:
    """It is written where it came from, or as another kind elsewhere."""
    self.write('one.txt', b'one')
    one = self.document(b'RichText')
    one.setSource(self.place('one.txt'))
    QTextCursor(one.textDocument()).insertText('no')
    del self.states[:]
    one.save()
    self.assertEqual(self.states, [STATE.Saving, STATE.Saved])
    self.assertEqual(self.read('one.txt'), b'noone')
    self.assertFalse(one.isModified())
    #  Markdown marks words whose letters are all equally wide, and which
    #  these are is up to the machine.
    for name, wanted in (('two.txt', rb'noone$'),
                         ('two.html', rb'<!DOCTYPE(.|\n)*noone'),
                         ('two.md', rb'`?noone`?\s*$')):
      with self.subTest(name=name):
        one.saveAs(self.place(name))
        self.assertEqual(one.status(), STATE.Saved)
        self.assertEqual(one.source(), self.place(name))
        self.assertRegex(self.read(name), rb'^' + wanted)
    self.assertEqual(self.read('one.txt'), b'noone')

  def test_wrong(self) -> None:
    """What cannot be read or written says so."""
    one = self.document()
    one.setSource(self.place('none.txt'))
    self.assertEqual(one.status(), STATE.ReadError)
    self.assertIn('none.txt', one.errorString())
    self.assertIn('errorString', self.told)
    one.saveAs(QUrl.fromLocalFile(self.folder + '/none/of/these.txt'))
    self.assertEqual(one.status(), STATE.WriteError)
    self.assertNotEqual(one.errorString(), '')
    one.saveAs(QUrl('http://127.0.0.1:9/a.txt'))
    self.assertEqual(one.status(), STATE.NonLocalFileError)

  def test_another(self) -> None:
    """A document of the program takes the place of the first."""
    one, other = self.document(), QTextDocument()
    other.setPlainText('stack')
    one.setTextDocument(other)
    self.assertIs(one.textDocument(), other)
    self.assertEqual(self.told, ['textDocument'])
    del self.told[:]
    one.setTextDocument(other)
    self.assertEqual(self.told, [])
    one.setModified(True)
    self.assertTrue(other.isModified())

  def test_told(self) -> None:
    """A program may tell of a change itself."""
    one = self.document()
    for name in ('textDocument', 'source', 'modified', 'status',
                 'errorString'):
      heard = []  # type: List[str]
      signal = getattr(one, '%sChanged' % name)
      signal.connect(lambda: heard.append(name))
      signal.emit()
      self.assertEqual(heard, [name])
