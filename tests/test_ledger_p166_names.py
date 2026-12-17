"""
TestLedgerP166Names tests the second names Qt gives a class by 'using' or
'typedef', as 'QLocale.Territory' for 'QLocale.Country', which were missing
until 2026-12-17 (the ledger's P166), and that a class binding an enumerating
class of another gets that one name alone (P169).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import pickle
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QEvent, QJsonDocument, QJsonValue, QLocale
from cutienator.QtCore import QObject, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The package, the second name, and what it stands for.
NAMES = (
    ('QtCore', 'QLocale.Territory', 'QtCore', 'QLocale.Country'),
    ('QtCore', 'QLibraryInfo.LibraryLocation',
     'QtCore', 'QLibraryInfo.LibraryPath'),
    ('QtCore', 'QLineF.IntersectType', 'QtCore', 'QLineF.IntersectionType'),
    ('QtCore', 'QJsonValue.JsonFormat',
     'QtCore', 'QJsonDocument.JsonFormat'),
    ('QtCore', 'QJsonArray.Iterator', 'QtCore', 'QJsonArray.iterator'),
    ('QtCore', 'QJsonArray.ConstIterator',
     'QtCore', 'QJsonArray.const_iterator'),
    ('QtCore', 'QJsonObject.Iterator', 'QtCore', 'QJsonObject.iterator'),
    ('QtCore', 'QJsonObject.ConstIterator',
     'QtCore', 'QJsonObject.const_iterator'),
    ('QtCore', 'QCborArray.iterator', 'QtCore', 'QCborArray.Iterator'),
    ('QtCore', 'QCborArray.const_iterator',
     'QtCore', 'QCborArray.ConstIterator'),
    ('QtCore', 'QCborMap.iterator', 'QtCore', 'QCborMap.Iterator'),
    ('QtCore', 'QCborMap.const_iterator',
     'QtCore', 'QCborMap.ConstIterator'),
    ('QtCore', 'QFuture.ConstIterator', 'QtCore', 'QFuture.const_iterator'),
    ('QtGui', 'QTextFrame.Iterator', 'QtGui', 'QTextFrame.iterator'),
    ('QtGui', 'QTextBlock.Iterator', 'QtGui', 'QTextBlock.iterator'),
    ('QtGui', 'QTouchEvent.TouchPoint', 'QtGui', 'QEventPoint'),
    ('QtWidgets', 'QMessageBox.Button',
     'QtWidgets', 'QMessageBox.StandardButton'),
    ('QtNetwork', 'QDtls.GeneratorParameters',
     'QtNetwork', 'QDtlsClientVerifier.GeneratorParameters'),
    ('QtNetwork', 'QHostAddress.NetworkLayerProtocol',
     'QtNetwork', 'QAbstractSocket.NetworkLayerProtocol'),
    ('QtNetwork', 'QHostAddress.IPv4Protocol',
     'QtNetwork', 'QAbstractSocket.IPv4Protocol'),
    ('QtNetwork', 'QHostAddress.IPv6Protocol',
     'QtNetwork', 'QAbstractSocket.IPv6Protocol'),
    ('QtNetwork', 'QHostAddress.AnyIPProtocol',
     'QtNetwork', 'QAbstractSocket.AnyIPProtocol'),
    ('QtNetwork', 'QHostAddress.UnknownNetworkLayerProtocol',
     'QtNetwork', 'QAbstractSocket.UnknownNetworkLayerProtocol'),
    ('QtCore5Compat', 'QTextCodec.ConversionFlags',
     'QtCore', 'QStringConverterBase.Flags'),
    ('QtCore5Compat', 'QTextCodec.ConverterState',
     'QtCore', 'QStringConverterBase.State'),
    ('QtCore5Compat', 'QTextCodec.ConvertInvalidToNull',
     'QtCore', 'QStringConverterBase.Flag.ConvertInvalidToNull'),
    ('QtCore5Compat', 'QTextCodec.DefaultConversion',
     'QtCore', 'QStringConverterBase.Flag.WriteBom'),
    ('QtCore5Compat', 'QTextCodec.IgnoreHeader',
     'QtCore', 'QStringConverterBase.Flag.ConvertInitialBom'),
)


class TestLedgerP166Names(BaseTest):
  """
  TestLedgerP166Names tests the second names of classes of Qt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def find(part: str, dotted: str) -> Any:
    """What a package of cutienator has at a name with dots."""
    found = importlib.import_module('cutienator.%s' % part)
    for step in dotted.split('.'):
      found = getattr(found, step)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_second_name_is_the_class_itself(self) -> None:
    """No copy and no subclass: 'QLocale.Territory is QLocale.Country'."""
    for part, name, realPart, real in NAMES:
      with self.subTest(name=name):
        self.assertIs(self.find(part, name), self.find(realPart, real))

  def test_a_territory_is_used_as_qt_writes_it(self) -> None:
    """The pages of Qt say 'QLocale.Territory.Denmark' alone."""
    danish = QLocale(QLocale.Language.Danish, QLocale.Territory.Denmark)
    self.assertIs(danish.territory(), QLocale.Territory.Denmark)
    self.assertIs(QLocale.Denmark, QLocale.Territory.Denmark)
    copied = pickle.loads(pickle.dumps(QLocale.Territory.Denmark))
    self.assertIs(copied, QLocale.Country.Denmark)

  def test_the_names_of_the_members_stay_where_they_are(self) -> None:
    """'using' names the class: QJsonValue has no 'Compact'."""
    self.assertIs(QJsonDocument.Compact, QJsonValue.JsonFormat.Compact)
    self.assertFalse(hasattr(QJsonValue, 'Compact'))
    self.assertIs(QJsonValue.Null, QJsonValue.Type.Null)

  def test_a_program_names_a_class_of_qt_in_its_own(self) -> None:
    """The class gets that name alone and has the others for itself, where
    it raised TypeError before."""

    class Own(QObject):
      """A class with names that members of Qt have too."""

      Kind = QEvent.Type
      Key = Qt.Key
      Close = 'my own'

      def Timer(self) -> str:
        """A function of the name of a member."""
        return 'mine'

    self.assertIs(Own.Kind, QEvent.Type)
    self.assertEqual(Own.Close, 'my own')
    self.assertEqual(Own().Timer(), 'mine')
    self.assertFalse(hasattr(Own, 'Paint'))
    self.assertFalse(hasattr(Own, 'Key_A'))
    self.assertIs(QEvent.Timer, QEvent.Type.Timer)
