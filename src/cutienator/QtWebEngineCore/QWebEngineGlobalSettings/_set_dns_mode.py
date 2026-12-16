"""
Qt's function 'QWebEngineGlobalSettings::setDnsMode', which belongs to no
class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from . import DnsMode


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(DnsMode)
  def setDnsMode(dnsMode: DnsMode) -> bool:
    """
    Calls Qt's 'bool QWebEngineGlobalSettings::setDnsMode(DnsMode dnsMode)':
    how every web page of the program finds the address of a name, by the
    system or by a server asked over HTTPS.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineglobalsettings.html#setDnsMode

    Parameters
    ----------

    dnsMode : DnsMode
      The mode and the addresses of the servers. Passed on as a value: Qt
      reads the C++ DnsMode, which stays Python's own.

    Returns
    -------

    bool
      False where a server was asked for and none of the addresses is one:
      nothing is changed then.
    """
    #  bool QWebEngineGlobalSettings::setDnsMode(DnsMode dnsMode)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_cute_set_dns_mode',
        CuteMixin._valueOf(dnsMode),
    )


setDnsMode = _Function.setDnsMode
