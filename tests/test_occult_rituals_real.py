"""
TestOccultRitualsReal tests 'Rituals' against the real package: its
ritual folder, its sigil files and its target file of QtCore, with the
Qt of the machine.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile

from worktoy.work_test import BaseTest

from cutienator import occult
from cutienator.occult import Rituals

#  Rituals of QtCore the tests run.
_MAKE = 'ritual_ZN7QObjectC1EPS_'
_DELETE = 'ritual_ZN7QObjectD1Ev'
_NAME = 'ritual_ZNK7QObject10objectNameEv'
_SET_NAME = 'ritual_ZN7QObject13setObjectNameE14QAnyStringView'
#  Rituals of QSize, taking and giving whole numbers.
_SIZE = 'ritual_ZN5QSizeC1Eii'
_WIDTH = 'ritual_ZNK5QSize5widthEv'
_SIZE_GONE = 'ritual_ZN5QSizeD1Ev'
#  Rituals of QMetaObject::Connection: making one, removing it, asking
#  it by the hand ritual, and Qt's 'operator RestrictedBool()', which has
#  no sigil, as it gives a pointer to a member and no address.
_CONNECTION = 'ritual_ZN11QMetaObject10ConnectionC1Ev'
_CONNECTION_GONE = 'ritual_ZN11QMetaObject10ConnectionD1Ev'
_CONNECTED = 'ritual_cute_connection_is_connected'
_RESTRICTED_BOOL = 'ritual_ZNK11QMetaObject10ConnectioncvMS0_PvEv'
#  Rituals of QString and QTranslator, telling the null text of Qt,
#  'QString()', from the empty one: 'QString::isNull', and
#  'QTranslator::load(filename, directory, search_delimiters, suffix)',
#  which looks for '.qm' files for a null suffix and for files with no
#  ending for an empty one.
_IS_NULL = 'ritual_ZNK7QString6isNullEv'
_TRANSLATOR = 'ritual_ZN11QTranslatorC1EP7QObject'
_TRANSLATOR_GONE = 'ritual_ZN11QTranslatorD1Ev'
_LOAD = 'ritual_ZN11QTranslator4loadERK7QStringS2_S2_S2_'
#  The first bytes of every '.qm' file, which Qt checks; a file of them
#  alone loads as a translation of nothing.
_QM_MAGIC = bytes((
    0x3C, 0xB8, 0x64, 0x18, 0xCA, 0xEF, 0x9C, 0x95,
    0xCD, 0x21, 0x1C, 0xBF, 0x60, 0xA1, 0xBD, 0xDD,
))


class TestOccultRitualsReal(BaseTest):
  """
  Tests what 'Rituals' does with the package as it is shipped: where it
  finds its ritual files, which parts have cute classes, and the target
  file of QtCore opened and run, text crossing both ways.

  What to know before adding a test
  ---------------------------------

  - These tests need the target file of QtCore built, as every test of a
    cute class does. They open it, and it stays open for the rest of
    the program, as it would in any program using cutienator.
  - The rules of 'Rituals' apart from the real package are tested by
    'TestOccultRituals', on a package made up for each test.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE PACKAGE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_ritual_folder_lies_beside_the_module(self) -> None:
    """The ritual files lie in 'rituals' beside the package 'occult'."""
    here = os.path.dirname(os.path.abspath(occult.__file__))
    self.assertEqual(
        Rituals.getRitualFolder(), os.path.join(here, 'rituals'))
    self.assertTrue(os.path.isdir(Rituals.getPartFolder('QtCore')))

  def test_the_parts_with_cute_classes(self) -> None:
    """The parts of Qt that are packages of cutienator, found once."""
    kept = Rituals.__cute_parts__
    try:
      Rituals.__cute_parts__ = None
      found = Rituals.getComponents()
      self.assertIn('QtCore', found)
      self.assertEqual(found, tuple(sorted(found)))
      self.assertIs(Rituals.getComponents(), found)
    finally:
      Rituals.__cute_parts__ = kept

  def test_qtcore_offers_the_rituals_of_text(self) -> None:
    """QtCore lists and offers the four rituals text crosses by, and a
    part of text needs nothing more."""
    for name in Rituals._getTextRituals():
      with self.subTest(name=name):
        self.assertIn('QtCore', Rituals.getPartsOf(name))
    Rituals._checkTextRituals('QtCore')
    opened = Rituals.getOpened('QtCore')
    for name in Rituals._getTextRituals():
      with self.subTest(name=name):
        self.assertNotIn(name, Rituals.getMissing('QtCore'))
        self.assertTrue(hasattr(opened, name))

  def test_the_target_file_of_qtcore_names_its_qt(self) -> None:
    """The target file of QtCore names the version of Qt it was built
    against by Qt's version tag, and having opened, the Qt running is no
    earlier one."""
    Rituals.getOpened('QtCore')
    built = Rituals._findBuiltQtVersion(Rituals.getTargetFile('QtCore'))
    self.assertIsNotNone(built)
    running = Rituals._findRunningQtVersion()
    self.assertIsNotNone(running)
    self.assertIs(Rituals._isOlderQt(running, built), False)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NUMBERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_whole_number_too_wide_is_refused(self) -> None:
    """A real QSize is made of numbers an 'int' holds, with a sign or
    without; one wider is refused before anything is made, where 'ctypes'
    would hand Qt what is left of it."""
    for given, width in ((-5, -5), (2 ** 32 - 1, -1), (2 ** 31, -2 ** 31)):
      with self.subTest(given=given):
        address = Rituals.callFrom('QtCore', _SIZE, given, 3)
        try:
          made = Rituals.callFrom('QtCore', _WIDTH, address)
          self.assertEqual(made, width)
        finally:
          Rituals.callFrom('QtCore', _SIZE_GONE, address)
    for given in (2 ** 32 + 7, 2 ** 40, -2 ** 31 - 1):
      with self.subTest(given=given):
        with self.assertRaises(OverflowError):
          Rituals.callFrom('QtCore', _SIZE, given, 3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONNECTIONS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_connection_is_asked_by_the_hand_ritual(self) -> None:
    """A connection to nothing says False by the hand ritual. Qt's
    'operator RestrictedBool()' gives a pointer to a member, -1 for a
    connection to nothing, which an address would read as true: no sigil
    lists it, so it is not run."""
    address = Rituals.callFrom('QtCore', _CONNECTION)
    try:
      self.assertIs(Rituals.callFrom('QtCore', _CONNECTED, address), False)
      self.assertEqual(Rituals.getPartsOf(_RESTRICTED_BOOL), ())
      with self.assertRaises(NotImplementedError):
        Rituals.callFrom('QtCore', _RESTRICTED_BOOL, address)
    finally:
      Rituals.callFrom('QtCore', _CONNECTION_GONE, address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXT   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_text_made_read_and_dropped(self) -> None:
    """A 'str' made a text of Qt reads back the same, letters beyond
    the first plane and lone surrogates too."""
    for text in ('', 'cute', 'rätsel ☃ 𝄞', 'lone \ud800 half'):
      with self.subTest(text=text):
        address = Rituals.giveText(text)
        try:
          self.assertEqual(Rituals.takeText(address), text)
        finally:
          Rituals._dropText(address)

  def test_a_text_held_and_released(self) -> None:
    """A text held for a call reads back the same when released."""
    for text in ('', 'cute', 'rätsel ☃ 𝄞'):
      with self.subTest(text=text):
        self.assertEqual(Rituals.releaseText(Rituals.holdText(text)), text)

  def test_a_ritual_taking_and_giving_text(self) -> None:
    """The name of a real QObject is set by a ritual taking text and read
    by one giving it."""
    address = Rituals.callFrom('QtCore', _MAKE, None)
    try:
      self.assertEqual(Rituals.callFrom('QtCore', _NAME, address), '')
      Rituals.callFrom('QtCore', _SET_NAME, address, 'cutie ☃ 𝄞')
      self.assertEqual(
          Rituals.callFrom('QtCore', _NAME, address), 'cutie ☃ 𝄞')
      self.assertEqual(
          Rituals.callFrom('QtCore', _NAME, address), 'cutie ☃ 𝄞')
    finally:
      Rituals.callFrom('QtCore', _DELETE, address)

  def test_the_null_text_of_qt(self) -> None:
    """The null text is a null QString, as Qt's 'QString()'; the empty
    text made of '' is not."""
    for made, null in ((Rituals._makeNullText(), True),
                       (Rituals.giveText(''), False),
                       (Rituals.giveText('cute'), False)):
      with self.subTest(null=null):
        try:
          self.assertIs(Rituals.callFrom('QtCore', _IS_NULL, made), null)
        finally:
          Rituals._dropText(made)

  def test_none_where_a_ritual_takes_text(self) -> None:
    """None where a ritual takes text hands Qt the null text, which Qt
    reads as that text left out: 'QTranslator::load' finds 'app_de.qm'
    for a null suffix and the delimiters '_.' for null ones, and with
    the empty texts finds no file 'app_de', as in C++."""
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'app_de.qm'), 'wb') as file:
        file.write(_QM_MAGIC)
      translator = Rituals.callFrom('QtCore', _TRANSLATOR, None)
      try:
        for args, loaded in ((('app_de', folder, None, None), True),
                             (('app_de', folder, '_.', '.qm'), True),
                             (('app_de', folder, '', ''), False),
                             (('app_de.qm', folder, None, None), True)):
          with self.subTest(args=args):
            self.assertIs(
                Rituals.callFrom('QtCore', _LOAD, translator, *args),
                loaded)
      finally:
        Rituals.callFrom('QtCore', _TRANSLATOR_GONE, translator)
