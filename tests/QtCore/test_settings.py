"""
TestSettings keeps settings in files of a folder of its own, and reads them
by Python too. By hand: Charon leaves what writes the settings of the machine
to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import configparser
import os

from cutienator.QtCore import QSettings, QStringList, QVariant

from tests.in_folder import InFolder

FORMAT = QSettings.Format
SCOPE = QSettings.Scope


class TestSettings(InFolder):
  """Each function of QSettings, on files of this folder alone."""

  def setUp(self) -> None:
    """Every place a QSettings may look in is this folder."""
    super().setUp()
    before = QSettings.defaultFormat()
    self.addCleanup(QSettings.setDefaultFormat, before)
    QSettings.setDefaultFormat(FORMAT.IniFormat)
    for scope, name in ((SCOPE.UserScope, 'user'),
                        (SCOPE.SystemScope, 'system')):
      QSettings.setPath(FORMAT.IniFormat, scope,
                        '%s/%s' % (self.folder, name))

  def test_written_and_read(self) -> None:
    """Values of several types go to a file and come back."""
    one = QSettings('a.ini', FORMAT.IniFormat)
    self.assertEqual(one.format(), FORMAT.IniFormat)
    self.assertTrue(one.isWritable())
    self.assertEqual(one.fileName(), '%s/a.ini' % self.folder)
    for key, value in (('text', 'abc'), ('number', 5), ('yes', True),
                       ('window/size', 2.5),
                       ('window/names', QStringList(['a', 'b']))):
      one.setValue(key, QVariant(value))
    one.sync()
    self.assertEqual(one.status(), QSettings.Status.NoError)
    told = configparser.ConfigParser()
    told.read('a.ini')
    self.assertEqual(told['General']['text'], 'abc')
    self.assertEqual(told['General']['number'], '5')
    self.assertEqual(told['window']['names'], 'a, b')
    other = QSettings('a.ini', FORMAT.IniFormat)
    self.assertEqual(other.value('text').toString(), 'abc')
    self.assertEqual(other.value('number').toInt()[0], 5)
    self.assertTrue(other.value('yes').toBool())
    self.assertEqual([*other.value('window/names').toStringList()],
                     ['a', 'b'])
    self.assertEqual(other.value('none', QVariant(7)).toInt()[0], 7)
    self.assertFalse(other.value('none').isValid())
    self.assertEqual(sorted(other.allKeys()), [
        'number', 'text', 'window/names', 'window/size', 'yes'])
    self.assertEqual(sorted(other.childKeys()), ['number', 'text', 'yes'])
    self.assertEqual([*other.childGroups()], ['window'])
    self.assertTrue(other.contains('window/size'))
    other.remove('window')
    self.assertFalse(other.contains('window/size'))
    other.clear()
    self.assertEqual([*other.allKeys()], [])

  def test_groups_and_arrays(self) -> None:
    """A group goes before the keys, and an array counts them."""
    one = QSettings('a.ini', FORMAT.IniFormat)
    one.beginGroup('window')
    one.beginGroup('inner')
    self.assertEqual(one.group(), 'window/inner')
    one.setValue('x', QVariant(1))
    one.endGroup()
    self.assertEqual(one.group(), 'window')
    one.endGroup()
    self.assertTrue(one.contains('window/inner/x'))
    one.beginWriteArray('rows')
    for at, text in enumerate(('a', 'b', 'c')):
      one.setArrayIndex(at)
      one.setValue('name', QVariant(text))
    one.endArray()
    self.assertEqual(one.beginReadArray('rows'), 3)
    one.setArrayIndex(1)
    self.assertEqual(one.value('name').toString(), 'b')
    one.endArray()
    self.assertEqual(one.value('rows/3/name').toString(), 'c')
    self.assertEqual(one.value('rows/size').toInt()[0], 3)

  def test_of_an_organization(self) -> None:
    """Those of the user first, then those of the machine."""
    #  Never 'QSettings('Org', 'App')': that is the real one of the user,
    #  whatever the default format is.
    form = FORMAT.IniFormat
    whole = QSettings(form, SCOPE.SystemScope, 'Org', 'App')
    whole.setValue('both', QVariant('system'))
    whole.setValue('alone', QVariant('system'))
    whole.sync()
    one = QSettings(form, SCOPE.UserScope, 'Org', 'App')
    self.assertEqual(one.organizationName(), 'Org')
    self.assertEqual(one.applicationName(), 'App')
    self.assertEqual(one.scope(), SCOPE.UserScope)
    self.assertEqual(whole.scope(), SCOPE.SystemScope)
    one.setValue('both', QVariant('user'))
    one.sync()
    self.assertTrue(os.path.isfile('user/Org/App.ini'))
    self.assertTrue(os.path.isfile('system/Org/App.ini'))
    self.assertEqual(one.value('both').toString(), 'user')
    self.assertEqual(one.value('alone').toString(), 'system')
    self.assertTrue(one.fallbacksEnabled())
    one.setFallbacksEnabled(False)
    self.assertFalse(one.fallbacksEnabled())
    self.assertFalse(one.contains('alone'))
    made = QSettings(form, SCOPE.UserScope, 'Org')
    self.assertEqual(made.applicationName(), '')
    self.assertEqual(made.fileName(), '%s/user/Org.ini' % self.folder)

  def test_atomic(self) -> None:
    """Whether a file is written whole or not at all."""
    one = QSettings('a.ini', FORMAT.IniFormat)
    self.assertTrue(one.isAtomicSyncRequired())
    one.setAtomicSyncRequired(False)
    self.assertFalse(one.isAtomicSyncRequired())
