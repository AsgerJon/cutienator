"""
TestIntegrate20261212Other2 tests, against the real target files, the
ways of handing objects over that 'CuteMixin' learned in the
integration of the review of 2026-12-12: a list and a member of an enum
Qt hands a function a class of a program wrote, by reference, filled in
place ('list reference', 'enum reference'), and a shared pointer such a
function gives back ('shared'). 'test_cute_cute_mixin' tests each with
stand-ins; here Qt's own C++ is on the other side.

The functions of Qt they are for stay left out in their class files
until the groups of those files take them in, so the table of the class
is put in place for the test alone. Where a check stands on a part of
Qt not installed here, or on a ritual the target files here do not have
yet, it is skipped, naming the ritual.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  What the tests hold until the process ends: objects Qt may still call.
_KEPT = []  # type: List[Any]

#  The start of what 'Rituals' raises for a ritual the target files here
#  do not offer: of a part not installed here, of a target file not built
#  here, or between Qt's own '#if' lines that do not hold here.
_NOT_HERE = re.compile(
    r"The ritual 'ritual_\w+' (calls a function the Qt of this machine "
    r"does not have|cannot be called on this machine|is not offered by)")

#  The key C++ knows 'parseSatelliteInfoFromNmea' by, and the ritual
#  that calls it as Qt does, through the table of the class: a C++
#  object of the Cute++ class calls the Python function handed over.
_NMEA_KEY = (
    '_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaEPKciR5QLis'
    'tI17QGeoSatelliteInfoERNS3_15SatelliteSystemE')
_NMEA_RITUAL = (
    'ritual_ZN24QNmeaSatelliteInfoSource26parseSatelliteInfoFromNmeaEPK'
    'ciR5QListI17QGeoSatelliteInfoERNS3_15SatelliteSystemE')
#  The same of 'parseSatellitesInUseFromNmea'.
_IN_USE_KEY = (
    '_ZN24QNmeaSatelliteInfoSource28parseSatellitesInUseFromNmeaEPKciR5QL'
    'istIiE')
_IN_USE_RITUAL = 'ritual%s' % _IN_USE_KEY


def _app() -> Any:
  """Gives the application of the tests: the one there is, or a new
  QCoreApplication."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestIntegrate20261212Other2(BaseTest):
  """The new ways of handing objects over, against Qt's own C++."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable[[], Any]) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not offer; anything else raised is
    raised."""
    try:
      return call()
    except NotImplementedError as missing:
      if _NOT_HERE.match(str(missing)) is None:
        raise
      self.skipTest('not offered here: %s' % str(missing)[:200])
    except OSError as missing:
      self.skipTest('a library of Qt the target file needs is not '
                    'installed here: %s' % str(missing)[:200])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'list reference' and 'enum reference'  # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _called(self, call: Callable[[], Any]) -> Any:
    """Gives what 'call' gives, or what it raised, as C++ calling a
    function a program wrote; skips the test where the ritual it stands
    on is not offered here, as '_orSkip'."""
    try:
      return call()
    except NotImplementedError as missing:
      if _NOT_HERE.match(str(missing)) is None:
        return missing
      self.skipTest('not offered here: %s' % str(missing)[:200])
    except Exception as exception:
      return exception

  def test_the_table_of_the_nmea_source(self) -> None:
    """The class file names both functions Qt calls among those a
    program can write anew, by the key C++ knows each by, and leaves
    none out (the ledger's P45, by hand on 2026-12-14)."""
    from cutienator.QtPositioning import QNmeaSatelliteInfoSource
    own = QNmeaSatelliteInfoSource.__dict__
    self.assertNotIn('__virtual_left_out__', own)
    table = own['__virtual_functions__']
    self.assertEqual(sorted(table), [
        'parseSatelliteInfoFromNmea', 'parseSatellitesInUseFromNmea'])
    self.assertEqual(table['parseSatelliteInfoFromNmea'][0][0], _NMEA_KEY)
    kinds = [how for _, how, _ in table['parseSatelliteInfoFromNmea'][0][2]]
    self.assertEqual(
        kinds, ['bytes', 'length', 'list reference', 'enum reference'])
    self.assertEqual(
        table['parseSatellitesInUseFromNmea'][0][0], _IN_USE_KEY)

  def test_satellites_in_use_written_by_a_program(self) -> None:
    """'parseSatellitesInUseFromNmea' of a class of a program is called
    by C++ with the bytes and the cute list standing for Qt's; what it
    adds is in Qt's list, and the member it gives is what C++ gets."""
    from cutienator.QtCore import QList
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    Source = QNmeaSatelliteInfoSource
    System = QGeoSatelliteInfo.SatelliteSystem
    seen = []  # type: List[Tuple[Any, ...]]

    class InUse(Source):
      """Says which satellites are in use."""

      def parseSatellitesInUseFromNmea(
          self, data: bytes, pnrsInUse: Any) -> Any:
        """Two satellites of Galileo."""
        seen.append((data, pnrsInUse.size()))
        pnrsInUse.append(3)
        pnrsInUse.append(4)
        return System.Galileo, pnrsInUse

    source = self._orSkip(lambda: InUse(Source.UpdateMode.SimulationMode))
    _KEPT.append(source)
    numbers = QList[int]()
    data = b'$GPGSA,A,3,03,04,,,,,,,,,,,1.0,1.0,1.0*30\r\n'
    given = self._called(lambda: source.uglySide.call(
        _IN_USE_RITUAL, data, len(data), numbers.uglySide.getAddress()))
    self.assertEqual(seen, [(data, 0)])
    self.assertEqual(given, System.Galileo.value)
    self.assertEqual([*numbers], [3, 4])

  def _parse(self, written: Callable, filled: int) -> Tuple[Any, ...]:
    """Makes a source of a class of a program that wrote
    'parseSatelliteInfoFromNmea' as 'written', has C++ call it as Qt
    does, on a C++ list of Qt holding 'filled' satellites and the system
    GPS, and gives what C++ got back, or what the call raised, the
    identifiers of the satellites the list holds after, and the number
    of the system."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QList
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    Source = QNmeaSatelliteInfoSource

    class Parsing(Source):
      """Parses as the test says."""

      def parseSatelliteInfoFromNmea(
          self, data: bytes, infos: Any, system: Any) -> Any:
        """What the test wrote."""
        return written(data, infos, system)

    source = self._orSkip(
        lambda: Parsing(Source.UpdateMode.SimulationMode))
    _KEPT.append(source)
    kind = QList[QGeoSatelliteInfo]._getMadeSpecialization()
    rituals, partName = kind.__list_rituals__, kind._getPartName()
    #  A list of Qt's own, which no cute object stands for, as the one
    #  Qt's 'parseNmeaData' hands over.
    qtList = Rituals.callFrom(partName, rituals['make'])
    try:
      for identifier in range(filled):
        info = QGeoSatelliteInfo()
        info.setSatelliteIdentifier(100 + identifier)
        Rituals.callFrom(partName, rituals['add'], qtList,
                         info.uglySide.getAddress())
      number = ctypes.c_int(QGeoSatelliteInfo.SatelliteSystem.GPS.value)
      data = b'$GPGSV,1,1,00*79\r\n'
      given = self._called(lambda: source.uglySide.call(
          _NMEA_RITUAL, data, len(data), qtList,
          ctypes.addressof(number)))
      view = kind._cuteAt(qtList)
      held = [one.satelliteIdentifier() for one in view]
      del view
    finally:
      Rituals.callFrom(partName, rituals['drop'], qtList)
    return given, held, number.value

  def test_satellites_filled_in_place(self) -> None:
    """The function is handed the bytes, the cute list standing for
    Qt's own and the member Qt holds; what it adds to the list is in
    Qt's list, and the member it gives back is written into Qt's."""
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    System = QGeoSatelliteInfo.SatelliteSystem
    Status = QNmeaSatelliteInfoSource.SatelliteInfoParseStatus
    seen = []  # type: List[Tuple[Any, ...]]

    def written(data: bytes, infos: Any, system: Any) -> Any:
      seen.append((data, infos.size(), system))
      info = QGeoSatelliteInfo()
      info.setSatelliteIdentifier(7)
      infos.append(info)
      return Status.FullyParsed, infos, System.Galileo

    given, held, number = self._parse(written, 0)
    self.assertEqual(seen, [(b'$GPGSV,1,1,00*79\r\n', 0, System.GPS)])
    self.assertEqual(given, Status.FullyParsed.value)
    self.assertEqual(held, [7])
    self.assertEqual(number, System.Galileo.value)

  def test_satellites_given_back_as_a_new_list(self) -> None:
    """A list of Python given back for Qt's empty list is added to it."""
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    System = QGeoSatelliteInfo.SatelliteSystem
    Status = QNmeaSatelliteInfoSource.SatelliteInfoParseStatus

    def written(data: bytes, infos: Any, system: Any) -> Any:
      made = []
      for identifier in (3, 4):
        info = QGeoSatelliteInfo()
        info.setSatelliteIdentifier(identifier)
        made.append(info)
      return Status.PartiallyParsed, made, System.GLONASS

    given, held, number = self._parse(written, 0)
    self.assertEqual(given, Status.PartiallyParsed.value)
    self.assertEqual(held, [3, 4])
    self.assertEqual(number, System.GLONASS.value)

  def test_satellites_refused_where_qt_holds_some(self) -> None:
    """Another list given back where Qt's list holds satellites is
    refused, and raised where Python called. Python writes nothing, so
    the member it gave is not written: the call is left to Qt's own, as
    for anything a function Qt calls raises, which parses the sentence
    itself."""
    from cutienator.QtPositioning import (QGeoSatelliteInfo,
                                          QNmeaSatelliteInfoSource)
    System = QGeoSatelliteInfo.SatelliteSystem
    Status = QNmeaSatelliteInfoSource.SatelliteInfoParseStatus

    def written(data: bytes, infos: Any, system: Any) -> Any:
      return Status.FullyParsed, [], System.Galileo

    given, held, number = self._parse(written, 2)
    self.assertIsInstance(given, ValueError)
    self.assertIn('holds 2 elements', str(given))
    self.assertNotEqual(number, System.Galileo.value)

  def test_numbers_into_a_list_and_a_set_of_qt(self) -> None:
    """A list of Python given back for a list or a set of whole numbers
    of Qt's own is added to it by its own ritual."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    from cutienator.QtCore import QList, QSet
    for root, where in ((QList, 'QList|number:int'),
                        (QSet, 'QSet|number:int')):
      with self.subTest(where=where):
        kind = root[int]._getMadeSpecialization()
        rituals = (kind.__dict__.get('__list_rituals__', None)
                   or kind.__set_rituals__)
        address = Rituals.callFrom('QtCore', rituals['make'])
        try:
          takes = (('address', 'list reference', where),)
          self.assertIsNone(CuteMixin._writeReferences(
              'f', ('void', 'nothing', ''), takes, (address,), [5, 6]))
          view = kind._cuteAt(address)
          self.assertEqual(sorted(view), [5, 6])
          del view
        finally:
          Rituals.callFrom('QtCore', rituals['drop'], address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'shared'  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_shared_pointer_given_back(self) -> None:
    """A QTextureImageData Python made, given back where Qt's function
    gives a 'QTextureImageDataPtr', is handed as a copy of a shared
    pointer to it, made by the ritual of the tag, which points at it."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    from cutienator import Qt3DRender
    tag = ('Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_'
           'QTextureImageData')
    where = 'Qt3DRender:Qt3DRender.QTextureImageData|Qt3DRender:%s' % tag
    data = Qt3DRender.QTextureImageData()
    address = self._orSkip(lambda: data.uglySide.getAddress())
    self.assertIs(data.uglySide.isOwned(), True)
    held = CuteMixin._handBack(
        'operator()', ('address', 'shared', where), data)
    self.assertIs(data.uglySide.isOwned(), False)
    self.assertEqual(Rituals.callFrom(
        'Qt3DRender', 'ritual_get_%s' % tag, held), address)
    self.assertEqual(data.__smart_holds__, {tag: held})
