"""
The ledger's P5: a ritual of a function of Qt that gives a
'std::unique_ptr' by value hands over the object itself, taken out of
the pointer, as RitualGenerator's SmartPointerExpert writes it. Five
rituals handed over a new 'std::unique_ptr' holding the object instead,
and their class files took that pointer for the object:
'QFormDataBuilder.buildMultiPart', and 'call', 'serverStream',
'clientStream' and 'bidiStream' of QGrpcClientBase. Written by hand on
2026-12-13; see 'bin/dev_tooling/by_hand.txt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import re
import sys
from typing import TYPE_CHECKING
from unittest import TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _makeApp() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _findRitualFiles() -> List[str]:
  """Gives the path of every ritual file cutienator ships."""
  import cutienator
  root = os.path.join(
      os.path.dirname(os.path.abspath(cutienator.__file__)), 'occult',
      'rituals')
  found = []  # type: List[str]
  for folder, _, names in os.walk(root):
    found.extend(
        os.path.join(folder, name) for name in names
        if name.endswith('.cpp'))
  return sorted(found)


class TestLedgerP5UniquePointers(TestCase):
  """A 'std::unique_ptr' given by value is handed over as its object."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _makeApp()

  def test_no_ritual_hands_over_the_pointer_itself(self) -> None:
    """No ritual file makes a new 'std::unique_ptr' to hand over: a cute
    class would take the pointer for the object it holds."""
    found = []  # type: List[str]
    for path in _findRitualFiles():
      with open(path, encoding='utf-8') as file:
        if 'new std::unique_ptr<' in file.read():
          found.append(os.path.basename(path))
    self.assertEqual(found, [])

  def test_the_five_rituals_take_the_object_out(self) -> None:
    """Each of the five rituals gives the address of the object, taken
    out of the pointer with 'release'."""
    import cutienator
    root = os.path.join(
        os.path.dirname(os.path.abspath(cutienator.__file__)), 'occult',
        'rituals')
    expected = (
      ('QtNetworkRituals', 'q_form_data_builder.cpp', 'QHttpMultiPart',
       'ritual_ZN16QFormDataBuilder14buildMultiPartE'),
      ('QtGrpcRituals', 'q_grpc_client_base.cpp', 'QGrpcCallReply',
       'ritual_ZN15QGrpcClientBase4callE'),
      ('QtGrpcRituals', 'q_grpc_client_base.cpp', 'QGrpcServerStream',
       'ritual_ZN15QGrpcClientBase12serverStreamE'),
      ('QtGrpcRituals', 'q_grpc_client_base.cpp', 'QGrpcClientStream',
       'ritual_ZN15QGrpcClientBase12clientStreamE'),
      ('QtGrpcRituals', 'q_grpc_client_base.cpp', 'QGrpcBidiStream',
       'ritual_ZN15QGrpcClientBase10bidiStreamE'),
    )
    for folder, name, given, ritual in expected:
      with self.subTest(ritual=ritual):
        with open(os.path.join(root, folder, name),
                  encoding='utf-8') as file:
          text = file.read()
        found = re.search(
            r'\n(\w+) \*%s\w*\((.*?)\n}\n' % re.escape(ritual), text, re.S)
        self.assertIsNotNone(found)
        self.assertEqual(found.group(1), given)
        self.assertIn(').release();', found.group(2))

  def test_build_multi_part_gives_a_multi_part(self) -> None:
    """'QFormDataBuilder().buildMultiPart()' gives a QHttpMultiPart
    that answers as one: it has the boundary Qt made for it, and takes a
    content type."""
    from cutienator.QtNetwork import QFormDataBuilder, QHttpMultiPart
    try:
      given = QFormDataBuilder().buildMultiPart()
    except NotImplementedError as exception:
      self.skipTest(str(exception))
    self.assertIsInstance(given, QHttpMultiPart)
    self.assertGreater(given.boundary().size(), 0)
    given.setContentType(QHttpMultiPart.ContentType.MixedType)
    given.setBoundary(given.boundary())
    del given
    gc.collect()


if __name__ == '__main__':
  main()
