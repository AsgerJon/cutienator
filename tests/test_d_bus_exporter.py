"""
TestDBusExporter tests what 'DBusExporter' decides without a bus: the
interface an object of a program offers.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestDBusExporter(BaseTest):
  """The name of the interface, as Qt makes it."""

  def test_interface_names(self) -> None:
    """The class info wins; else the application, its domain the other
    way round, and the class; else 'local.'."""
    from cutienator.QtCore import QCoreApplication, QObject
    from cutienator.QtDBus._d_bus_exporter import DBusExporter
    _makeApp()
    name = QCoreApplication.applicationName()
    domain = QCoreApplication.organizationDomain()

    class Notes(QObject):
      """No class info."""

    class Named(QObject, **{'D-Bus Interface': 'org.example.Named'}):
      """Its class info names it."""

    notes = Notes()
    try:
      for appName, appDomain, expected in (
          ('', '', 'local.Notes'),
          ('notes', '', 'local.notes.Notes'),
          ('notes', 'example.com', 'com.example.notes.Notes'),
          ('my-notes', '9lives.org', 'org._9lives.my_notes.Notes'),
          ('my notes', 'example.com', 'local.Notes')):
        with self.subTest(appName=appName, appDomain=appDomain):
          QCoreApplication.setApplicationName(appName)
          QCoreApplication.setOrganizationDomain(appDomain)
          self.assertEqual(DBusExporter.interfaceOf(notes), expected)
          self.assertEqual(DBusExporter.interfaceOf(Named()),
                           'org.example.Named')
    finally:
      QCoreApplication.setApplicationName(name)
      QCoreApplication.setOrganizationDomain(domain)
