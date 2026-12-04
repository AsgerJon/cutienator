"""NotificationsTranslator speaks for the notifications of the desktop."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import datetime
import itertools
import subprocess
import sys
from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault
from ._d_bus_translator import DBusTranslator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

#  The service, its interface and errors.
SERVICE = 'org.freedesktop.Notifications'
PATH = '/org/freedesktop/Notifications'
UNKNOWN_METHOD = 'org.freedesktop.DBus.Error.UnknownMethod'
SERVICE_UNKNOWN = 'org.freedesktop.DBus.Error.ServiceUnknown'
FAILED = 'org.freedesktop.DBus.Error.Failed'


class NotificationsTranslator(DBusTranslator):
  """
  Speaks for 'org.freedesktop.Notifications', the notifications of the
  desktop on Linux, where no D-Bus runs; see 'DBusTranslators'. It
  offers the methods of the standard of freedesktop.org, with their
  types, and shows each notification with the system's own means:

  - Windows: a toast, through PyWinRT ('winrt-Windows.UI.Notifications',
    installed by 'pip install cutienator[native]' on Windows; where it
    is not, 'Notify' raises NotImplementedError, naming the package).
    Windows shows a toast of a program it knows by its AppUserModelID;
    the name of the application is given as it, as
    'QCoreApplication.applicationName', else
    'cutienator'.
  - macOS: a notification of Notification Center, through 'osascript',
    as AppleScript's 'display notification' shows one, which needs no
    bundle of the program.
  - Elsewhere, as on Linux with no D-Bus running, no notification can be
    shown: 'Notify' raises DBusFault 'ServiceUnknown'.

  'Notify' gives the number of the notification, or the one it replaces.
  'CloseNotification' takes a toast away on Windows; macOS does not let
  a notification 'osascript' showed be taken away, and the call does
  nothing there but send the signal. The signals of the standard go to
  each function listening: 'NotificationClosed' as a notification is
  closed by 'CloseNotification' (reason 3), and on Windows as the user
  dismisses a toast (2) or its time runs out (1); 'ActionInvoked' with
  the action 'default' as the user clicks a toast, as the standard
  names a click on the notification itself.

  'setBackend' puts other functions in the place of the system's, as
  tests do.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  What the service offers, as 'DBusRemote' reads a description: each
  #  method with its interface, the signatures in and out.
  __offered_methods__ = {
      'Notify': [(SERVICE, ['s', 'u', 's', 's', 's', 'as', 'a{sv}', 'i'],
                  ['u'])],
      'CloseNotification': [(SERVICE, ['u'], [])],
      'GetCapabilities': [(SERVICE, [], ['as'])],
      'GetServerInformation': [(SERVICE, [], ['s', 's', 's', 's'])],
  }
  __offered_signals__ = {
      'NotificationClosed': (SERVICE, ['u', 'u']),
      'ActionInvoked': (SERVICE, ['u', 's']),
  }

  #  Private Variables
  #  The functions showing and closing a notification; the next number;
  #  and the toasts shown on Windows, by number.
  __show_function__ = None
  __close_function__ = None
  __next_numbers__ = None
  __shown_toasts__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """The translator, showing with the means of the system it runs on."""
    self.__signal_listeners__ = None
    self.__next_numbers__ = itertools.count(1)
    self.__shown_toasts__ = {}
    if sys.platform == 'win32':
      self.setBackend(self._showWindows, self._closeWindows)
    elif sys.platform == 'darwin':
      self.setBackend(self._showMac, self._closeMac)
    else:
      self.setBackend(self._showNowhere, self._closeMac)

  def setBackend(self, show: Callable, close: Callable) -> None:
    """Puts functions in the place of the system's: 'show' takes the
    number, the application, the title, the text and the time to show
    in milliseconds; 'close' the number."""
    self.__show_function__ = show
    self.__close_function__ = close

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def call(self, interface: str, member: str,
           values: List[Any]) -> List[Any]:
    """
    Does a call of the service, as the standard says, and gives the
    values of its answer.

    Raises
    ------

    DBusFault
      No method of the name, or the system could not show it.
    """
    if member == 'Notify':
      app, replaces, _, summary, body, _, _, timeout = values
      number = replaces or next(self.__next_numbers__)
      try:
        self.__show_function__(number, app, summary, body, timeout)
      except (DBusFault, NotImplementedError):
        raise
      except Exception as exception:
        raise DBusFault(FAILED, '%s: %s' % (type(exception).__name__,
                                            exception))
      return [number]
    if member == 'CloseNotification':
      self.__close_function__(values[0])
      self.emitSignal(PATH, SERVICE, 'NotificationClosed',
                      [int(values[0]), 3])
      return []
    if member == 'GetCapabilities':
      return [['body']]
    if member == 'GetServerInformation':
      return ['cutienator', 'cutienator', self._version(), '1.2']
    raise DBusFault(UNKNOWN_METHOD, 'No method %r of %s.' % (member,
                                                             SERVICE))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _version() -> str:
    """Gives the version of cutienator, as installed."""
    try:
      from importlib import metadata
      return metadata.version('cutienator')
    except Exception:
      return 'unknown'

  @staticmethod
  def _appName(app: str) -> str:
    """Gives the name of the application a notification is shown for."""
    from ..QtCore import QCoreApplication
    return QCoreApplication.applicationName() or app or 'cutienator'

  def _showWindows(self, number: int, app: str, summary: str, body: str,
                   timeout: int) -> None:
    """
    Shows a toast of Windows, through PyWinRT.

    Raises
    ------

    NotImplementedError
      PyWinRT's notifications are not installed here.
    """
    from ..native import NativeLibrary
    toasts = NativeLibrary.load(
        'winrt.windows.ui.notifications', 'winrt-Windows.UI.Notifications',
        'a notification of the desktop on Windows')
    NativeLibrary.load('winrt.windows.data.xml.dom',
                       'winrt-Windows.Data.Xml.Dom',
                       'a notification of the desktop on Windows')
    ToastNotification = toasts.ToastNotification
    ToastNotificationManager = toasts.ToastNotificationManager
    ToastTemplateType = toasts.ToastTemplateType
    template = ToastNotificationManager.get_template_content(
        ToastTemplateType.TOAST_TEXT02)
    texts = template.get_elements_by_tag_name('text')
    texts.item(0).append_child(template.create_text_node(summary))
    texts.item(1).append_child(template.create_text_node(body))
    toast = ToastNotification(template)
    if timeout > 0:
      toast.expiration_time = datetime.datetime.now(
          datetime.timezone.utc) + datetime.timedelta(milliseconds=timeout)
    notifier = ToastNotificationManager.create_toast_notifier(
        self._appName(app))
    self._watchToast(number, toast)
    notifier.show(toast)
    self.__shown_toasts__[number] = (notifier, toast)

  def _watchToast(self, number: int, toast: Any) -> None:
    """Sends the signals of the standard as the user clicks or dismisses
    a toast, or its time runs out; queued to the thread of Qt's loop, as
    Windows tells it in a thread of its own."""
    from ..native import MainThread

    def closed(reason: int) -> None:
      self.__shown_toasts__.pop(number, None)
      self.emitSignal(PATH, SERVICE, 'NotificationClosed',
                      [number, reason])

    def activated(*_: Any) -> None:
      MainThread.call(self.emitSignal, PATH, SERVICE, 'ActionInvoked',
                      [number, 'default'])
      MainThread.call(closed, 2)

    def dismissed(sender: Any, arguments: Any) -> None:
      reason = int(getattr(arguments.reason, 'value', arguments.reason))
      MainThread.call(closed, {0: 2, 1: 3, 2: 1}.get(reason, 4))

    toast.add_activated(activated)
    toast.add_dismissed(dismissed)

  def _closeWindows(self, number: int) -> None:
    """Takes a toast of Windows away."""
    shown = self.__shown_toasts__.pop(number, None)
    if shown is not None:
      notifier, toast = shown
      notifier.hide(toast)

  @staticmethod
  def _quoted(text: str) -> str:
    """Gives text as a string of AppleScript."""
    return '"%s"' % text.replace('\\', '\\\\').replace('"', '\\"')

  def _showMac(self, number: int, app: str, summary: str, body: str,
               timeout: int) -> None:
    """
    Shows a notification of Notification Center, as AppleScript's
    'display notification' does.

    Raises
    ------

    DBusFault
      'osascript' refused it.
    """
    script = 'display notification %s with title %s subtitle %s' % (
        self._quoted(body), self._quoted(summary),
        self._quoted(self._appName(app)))
    done = subprocess.run(('osascript', '-e', script),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          universal_newlines=True, timeout=10)
    if done.returncode:
      raise DBusFault(FAILED, 'osascript: %s' % done.stderr.strip())

  @staticmethod
  def _closeMac(number: int) -> None:
    """Does nothing: macOS does not let a notification of 'osascript'
    be taken away."""

  @staticmethod
  def _showNowhere(number: int, app: str, summary: str, body: str,
                   timeout: int) -> None:
    """
    Raises: this system has no means of its own to show a notification
    where no D-Bus runs.

    Raises
    ------

    DBusFault
      Always: 'ServiceUnknown'.
    """
    infoSpec = """No notification service runs here: D-Bus is not
    connected, and only Windows and macOS have one cutienator speaks
    for without it."""
    raise DBusFault(SERVICE_UNKNOWN, ' '.join(infoSpec.split()))
