"""
QQuickWebEngineSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineSettings in
#  'QtWebEngineQuick/private/qquickwebenginesettings_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, Signal
from ..QtCore import QObject


class QQuickWebEngineSettings(QObject):
  """
  The cute side of Qt's QQuickWebEngineSettings: what the pages of one web
  view of Qt Quick may do, and how they are shown:

    settings = view.settings()
    settings.setJavascriptCanOpenWindows(False)
    settings.setForceDarkMode(True)

  It is built on the cute 'QObject', as Qt's QQuickWebEngineSettings is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name.
  'QQuickWebEngineView.settings' hands out those of the view.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webenginesettings.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineSettings offers a program: the getter,
  the setter and the signal of each of its 41 settings, and its 2 enumerating
  classes.

  What to expect
  --------------

  - Each view has its own. One with Qt's default profile goes by
    'WebEngine.settings' of QML in what it was not told itself.
  - Qt removes the C++ object together with the view. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. Qt would go on using one that went before:
    'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating classes Qt writes inside
  #  QQuickWebEngineSettings.

  class UnknownUrlSchemePolicy(CuteNum):
    """
    The enum 'QQuickWebEngineSettings::UnknownUrlSchemePolicy' of Qt, with
    the 3 names Qt gives in it.
    """

    DisallowUnknownUrlSchemes = Kee[int](1)
    AllowUnknownUrlSchemesFromUserInteraction = Kee[int](2)
    AllowAllUnknownUrlSchemes = Kee[int](3)

  class ImageAnimationPolicy(CuteNum, scoped=True):
    """
    The enum 'QQuickWebEngineSettings::ImageAnimationPolicy' of Qt, with the
    3 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Allow = Kee[int](1)
    AnimateOnce = Kee[int](2)
    Disallow = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineSettings'
  #  The signals Qt declares in QQuickWebEngineSettings, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'autoLoadImagesChanged', 'javascriptEnabledChanged',
      'javascriptCanOpenWindowsChanged',
      'javascriptCanAccessClipboardChanged',
      'linksIncludedInFocusChainChanged', 'localStorageEnabledChanged',
      'localContentCanAccessRemoteUrlsChanged',
      'spatialNavigationEnabledChanged',
      'localContentCanAccessFileUrlsChanged',
      'hyperlinkAuditingEnabledChanged', 'errorPageEnabledChanged',
      'pluginsEnabledChanged', 'fullScreenSupportEnabledChanged',
      'screenCaptureEnabledChanged', 'webGLEnabledChanged',
      'accelerated2dCanvasEnabledChanged', 'autoLoadIconsForPageChanged',
      'touchIconsEnabledChanged', 'focusOnNavigationEnabledChanged',
      'printElementBackgroundsChanged', 'allowRunningInsecureContentChanged',
      'allowGeolocationOnInsecureOriginsChanged',
      'allowWindowActivationFromJavaScriptChanged', 'showScrollBarsChanged',
      'playbackRequiresUserGestureChanged',
      'webRTCPublicInterfacesOnlyChanged', 'javascriptCanPasteChanged',
      'dnsPrefetchEnabledChanged', 'pdfViewerEnabledChanged',
      'navigateOnDropEnabledChanged', 'readingFromCanvasEnabledChanged',
      'forceDarkModeChanged', 'scrollAnimatorEnabledChanged',
      'printHeaderAndFooterChanged', 'preferCSSMarginsForPrintingChanged',
      'touchEventsApiEnabledChanged', 'backForwardCacheEnabledChanged',
      'trimAccessibilityIdentifiersChanged', 'defaultTextEncodingChanged',
      'unknownUrlSchemePolicyChanged', 'imageAnimationPolicyChanged',
  )

  #  A program may use a QQuickWebEngineSettings and may not make one by its
  #  name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater' is
  #  refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the view or the profile it belongs to'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def autoLoadImages(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::autoLoadImages() const':
    whether the pictures of a page are loaded with it. True at first.
    """
    #  bool QQuickWebEngineSettings::autoLoadImages() const
    return self.uglySide.call('ritual_cute_web_settings_auto_load_images')

  def javascriptEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::javascriptEnabled() const':
    whether the scripts of a page run. True at first.
    """
    #  bool QQuickWebEngineSettings::javascriptEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_javascript_enabled')

  def javascriptCanOpenWindows(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::javascriptCanOpenWindows()
    const': whether a script may open a window the user did not ask for. True
    at first.
    """
    #  bool QQuickWebEngineSettings::javascriptCanOpenWindows() const
    return self.uglySide.call(
        'ritual_cute_web_settings_javascript_can_open_windows')

  def javascriptCanAccessClipboard(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::javascriptCanAccessClipboard()
    const': whether a script may write into the clipboard, where the user did
    something for it. False at first.
    """
    #  bool QQuickWebEngineSettings::javascriptCanAccessClipboard() const
    return self.uglySide.call(
        'ritual_cute_web_settings_javascript_can_access_clipboard')

  def linksIncludedInFocusChain(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::linksIncludedInFocusChain()
    const': whether the keyboard goes to the links of a page as well. True at
    first.
    """
    #  bool QQuickWebEngineSettings::linksIncludedInFocusChain() const
    return self.uglySide.call(
        'ritual_cute_web_settings_links_included_in_focus_chain')

  def localStorageEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::localStorageEnabled() const':
    whether a page may keep data by 'localStorage'. True at first.
    """
    #  bool QQuickWebEngineSettings::localStorageEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_local_storage_enabled')

  def localContentCanAccessRemoteUrls(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickWebEngineSettings::localContentCanAccessRemoteUrls() const':
    whether a page of this computer may load what is elsewhere. False at
    first. While it is true, 'localContentCanAccessFileUrls()' is false where
    that was never set.
    """
    #  bool QQuickWebEngineSettings::localContentCanAccessRemoteUrls() const
    return self.uglySide.call(
        'ritual_cute_web_settings_local_content_can_access_remote_urls')

  def spatialNavigationEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::spatialNavigationEnabled()
    const': whether the arrow keys go from one link or field to the next.
    False at first.
    """
    #  bool QQuickWebEngineSettings::spatialNavigationEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_spatial_navigation_enabled')

  def localContentCanAccessFileUrls(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::localContentCanAccessFileUrls()
    const': whether a page of this computer may load other files of it. True
    at first.
    """
    #  bool QQuickWebEngineSettings::localContentCanAccessFileUrls() const
    return self.uglySide.call(
        'ritual_cute_web_settings_local_content_can_access_file_urls')

  def hyperlinkAuditingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::hyperlinkAuditingEnabled()
    const': whether the 'ping' of a link is sent. False at first.
    """
    #  bool QQuickWebEngineSettings::hyperlinkAuditingEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_hyperlink_auditing_enabled')

  def errorPageEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::errorPageEnabled() const':
    whether a page of Chromium's own is shown where one cannot be loaded.
    True at first.
    """
    #  bool QQuickWebEngineSettings::errorPageEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_error_page_enabled')

  def pluginsEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::pluginsEnabled() const':
    whether plugins run in a page. False at first.
    """
    #  bool QQuickWebEngineSettings::pluginsEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_plugins_enabled')

  def fullScreenSupportEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::fullScreenSupportEnabled()
    const': whether a page may ask to fill the screen. True at first.
    """
    #  bool QQuickWebEngineSettings::fullScreenSupportEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_full_screen_support_enabled')

  def screenCaptureEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::screenCaptureEnabled() const':
    whether a page may ask to record the screen. False at first.
    """
    #  bool QQuickWebEngineSettings::screenCaptureEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_screen_capture_enabled')

  def webGLEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::webGLEnabled() const': whether
    a page may draw by WebGL. What it is at first is up to the computer.
    """
    #  bool QQuickWebEngineSettings::webGLEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_web_glenabled')

  def accelerated2dCanvasEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::accelerated2dCanvasEnabled()
    const': whether a canvas of two dimensions is drawn by OpenGL. What it is
    at first is up to the computer.
    """
    #  bool QQuickWebEngineSettings::accelerated2dCanvasEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_accelerated2d_canvas_enabled')

  def autoLoadIconsForPage(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::autoLoadIconsForPage() const':
    whether the icon of a page is loaded with it. True at first.
    """
    #  bool QQuickWebEngineSettings::autoLoadIconsForPage() const
    return self.uglySide.call(
        'ritual_cute_web_settings_auto_load_icons_for_page')

  def touchIconsEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::touchIconsEnabled() const':
    whether the icons made for touch screens are taken. False at first.
    """
    #  bool QQuickWebEngineSettings::touchIconsEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_touch_icons_enabled')

  def focusOnNavigationEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::focusOnNavigationEnabled()
    const': whether the view gets the keyboard as a page is loaded. False at
    first.
    """
    #  bool QQuickWebEngineSettings::focusOnNavigationEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_focus_on_navigation_enabled')

  def printElementBackgrounds(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::printElementBackgrounds()
    const': whether the backgrounds of a page are printed. True at first.
    """
    #  bool QQuickWebEngineSettings::printElementBackgrounds() const
    return self.uglySide.call(
        'ritual_cute_web_settings_print_element_backgrounds')

  def allowRunningInsecureContent(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::allowRunningInsecureContent()
    const': whether a page of HTTPS may run scripts that come by HTTP. False
    at first.
    """
    #  bool QQuickWebEngineSettings::allowRunningInsecureContent() const
    return self.uglySide.call(
        'ritual_cute_web_settings_allow_running_insecure_content')

  def allowGeolocationOnInsecureOrigins(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickWebEngineSettings::allowGeolocationOnInsecureOrigins() const':
    whether a page that did not come by HTTPS may ask where the user is.
    False at first.
    """
    #  bool QQuickWebEngineSettings::allowGeolocationOnInsecureOrigins()
    #      const
    return self.uglySide.call(
        'ritual_cute_web_settings_allow_geolocation_on_insecure_origins')

  def allowWindowActivationFromJavaScript(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickWebEngineSettings::allowWindowActivationFromJavaScript() const':
    whether a script may bring its window to the front by 'window.focus()'.
    False at first.
    """
    #  bool QQuickWebEngineSettings::allowWindowActivationFromJavaScript()
    #      const
    return self.uglySide.call(
        'ritual_cute_web_settings_allow_window_activation')

  def showScrollBars(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::showScrollBars() const':
    whether scroll bars are shown. True at first.
    """
    #  bool QQuickWebEngineSettings::showScrollBars() const
    return self.uglySide.call('ritual_cute_web_settings_show_scroll_bars')

  def playbackRequiresUserGesture(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::playbackRequiresUserGesture()
    const': whether sounds and films wait until the user did something in the
    page. False at first.
    """
    #  bool QQuickWebEngineSettings::playbackRequiresUserGesture() const
    return self.uglySide.call(
        'ritual_cute_web_settings_playback_requires_user_gesture')

  def webRTCPublicInterfacesOnly(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::webRTCPublicInterfacesOnly()
    const': whether WebRTC goes by the public addresses of this computer
    alone. False at first.
    """
    #  bool QQuickWebEngineSettings::webRTCPublicInterfacesOnly() const
    return self.uglySide.call(
        'ritual_cute_web_settings_web_rtcpublic_interfaces_only')

  def javascriptCanPaste(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::javascriptCanPaste() const':
    whether a script may read the clipboard. False at first. It does so only
    where 'javascriptCanAccessClipboard()' is true as well.
    """
    #  bool QQuickWebEngineSettings::javascriptCanPaste() const
    return self.uglySide.call(
        'ritual_cute_web_settings_javascript_can_paste')

  def dnsPrefetchEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::dnsPrefetchEnabled() const':
    whether the servers behind the links of a page are looked up ahead of a
    click. False at first.
    """
    #  bool QQuickWebEngineSettings::dnsPrefetchEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_dns_prefetch_enabled')

  def pdfViewerEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::pdfViewerEnabled() const':
    whether a PDF is shown in the view, not downloaded. True at first.
    """
    #  bool QQuickWebEngineSettings::pdfViewerEnabled() const
    return self.uglySide.call('ritual_cute_web_settings_pdf_viewer_enabled')

  def navigateOnDropEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::navigateOnDropEnabled() const':
    whether an address dropped on the view is loaded. True at first.
    """
    #  bool QQuickWebEngineSettings::navigateOnDropEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_navigate_on_drop_enabled')

  def readingFromCanvasEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::readingFromCanvasEnabled()
    const': whether a script may read what is drawn on a canvas. True at
    first.
    """
    #  bool QQuickWebEngineSettings::readingFromCanvasEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_reading_from_canvas_enabled')

  def forceDarkMode(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::forceDarkMode() const': whether
    every page is drawn dark. False at first.
    """
    #  bool QQuickWebEngineSettings::forceDarkMode() const
    return self.uglySide.call('ritual_cute_web_settings_force_dark_mode')

  def scrollAnimatorEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::scrollAnimatorEnabled() const':
    whether scrolling is animated. False at first.
    """
    #  bool QQuickWebEngineSettings::scrollAnimatorEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_scroll_animator_enabled')

  def printHeaderAndFooter(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::printHeaderAndFooter() const':
    whether the address, the title, the date and the number of the page are
    printed at its top and bottom. False at first.
    """
    #  bool QQuickWebEngineSettings::printHeaderAndFooter() const
    return self.uglySide.call(
        'ritual_cute_web_settings_print_header_and_footer')

  def preferCSSMarginsForPrinting(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::preferCSSMarginsForPrinting()
    const': whether the margins a page sets itself are taken in printing.
    False at first.
    """
    #  bool QQuickWebEngineSettings::preferCSSMarginsForPrinting() const
    return self.uglySide.call(
        'ritual_cute_web_settings_prefer_cssmargins_for_printing')

  def touchEventsApiEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::touchEventsApiEnabled() const':
    whether a script has the functions for touches, as 'ontouchstart'. What
    it is at first is up to the computer.
    """
    #  bool QQuickWebEngineSettings::touchEventsApiEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_touch_events_api_enabled')

  def backForwardCacheEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::backForwardCacheEnabled()
    const': whether pages are kept to go back and forward quickly. False at
    first.
    """
    #  bool QQuickWebEngineSettings::backForwardCacheEnabled() const
    return self.uglySide.call(
        'ritual_cute_web_settings_back_forward_cache_enabled')

  def trimAccessibilityIdentifiers(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineSettings::trimAccessibilityIdentifiers()
    const': whether the 'id' of an element of a page stands alone in its
    'QAccessible.Identifier', without the elements it is in. False at first.
    """
    #  bool QQuickWebEngineSettings::trimAccessibilityIdentifiers() const
    return self.uglySide.call(
        'ritual_cute_web_settings_trim_accessibility_identifiers')

  def defaultTextEncoding(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineSettings::defaultTextEncoding()
    const': the encoding of a page that names none, 'ISO-8859-1' at first.
    """
    #  QString QQuickWebEngineSettings::defaultTextEncoding() const
    return self.uglySide.call(
        'ritual_cute_web_settings_default_text_encoding')

  def unknownUrlSchemePolicy(
      self,
  ) -> QQuickWebEngineSettings.UnknownUrlSchemePolicy:
    """
    Calls Qt's 'UnknownUrlSchemePolicy
    QQuickWebEngineSettings::unknownUrlSchemePolicy() const': what becomes of
    an address Chromium does not know, as 'mailto:'. Those the user clicks on
    are let through at first.

    Returns
    -------

    QQuickWebEngineSettings.UnknownUrlSchemePolicy
      The member standing for the number Qt gave back.
    """
    #  UnknownUrlSchemePolicy
    #      QQuickWebEngineSettings::unknownUrlSchemePolicy() const
    number = self.uglySide.call(
        'ritual_cute_web_settings_unknown_url_scheme_policy')
    return QQuickWebEngineSettings.UnknownUrlSchemePolicy(number)

  def imageAnimationPolicy(
      self,
  ) -> QQuickWebEngineSettings.ImageAnimationPolicy:
    """
    Calls Qt's 'ImageAnimationPolicy
    QQuickWebEngineSettings::imageAnimationPolicy() const': whether a picture
    that moves does so, always at first.

    Returns
    -------

    QQuickWebEngineSettings.ImageAnimationPolicy
      The member standing for the number Qt gave back.
    """
    #  ImageAnimationPolicy QQuickWebEngineSettings::imageAnimationPolicy()
    #      const
    number = self.uglySide.call(
        'ritual_cute_web_settings_image_animation_policy')
    return QQuickWebEngineSettings.ImageAnimationPolicy(number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAutoLoadImages(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setAutoLoadImages(bool on)':
    sets whether the pictures of a page are loaded with it. The signal
    'autoLoadImagesChanged' is sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setAutoLoadImages(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_auto_load_images', on)

  @overload(bool)
  def setJavascriptEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setJavascriptEnabled(bool on)':
    sets whether the scripts of a page run. The signal
    'javascriptEnabledChanged' is sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setJavascriptEnabled(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_javascript_enabled', on)

  @overload(bool)
  def setJavascriptCanOpenWindows(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setJavascriptCanOpenWindows(bool on)': sets
    whether a script may open a window the user did not ask for. The signal
    'javascriptCanOpenWindowsChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setJavascriptCanOpenWindows(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_javascript_can_open_windows', on)

  @overload(bool)
  def setJavascriptCanAccessClipboard(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setJavascriptCanAccessClipboard(bool on)': sets
    whether a script may write into the clipboard, where the user did
    something for it. The signal 'javascriptCanAccessClipboardChanged' is
    sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setJavascriptCanAccessClipboard(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_javascript_can_access_clipboard', on)

  @overload(bool)
  def setLinksIncludedInFocusChain(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setLinksIncludedInFocusChain(bool on)': sets
    whether the keyboard goes to the links of a page as well. The signal
    'linksIncludedInFocusChainChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setLinksIncludedInFocusChain(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_links_included_in_focus_chain', on)

  @overload(bool)
  def setLocalStorageEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setLocalStorageEnabled(bool
    on)': sets whether a page may keep data by 'localStorage'. The signal
    'localStorageEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setLocalStorageEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_local_storage_enabled', on)

  @overload(bool)
  def setLocalContentCanAccessRemoteUrls(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setLocalContentCanAccessRemoteUrls(bool on)':
    sets whether a page of this computer may load what is elsewhere. While it
    is true, 'localContentCanAccessFileUrls()' is false where that was never
    set. The signal 'localContentCanAccessRemoteUrlsChanged' is sent where
    that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setLocalContentCanAccessRemoteUrls(bool
    #      on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_local_content_can_access_remote_urls',
        on)

  @overload(bool)
  def setSpatialNavigationEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setSpatialNavigationEnabled(bool on)': sets
    whether the arrow keys go from one link or field to the next. The signal
    'spatialNavigationEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setSpatialNavigationEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_spatial_navigation_enabled', on)

  @overload(bool)
  def setLocalContentCanAccessFileUrls(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setLocalContentCanAccessFileUrls(bool on)': sets
    whether a page of this computer may load other files of it. The signal
    'localContentCanAccessFileUrlsChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setLocalContentCanAccessFileUrls(bool
    #      on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_local_content_can_access_file_urls',
        on)

  @overload(bool)
  def setHyperlinkAuditingEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setHyperlinkAuditingEnabled(bool on)': sets
    whether the 'ping' of a link is sent. The signal
    'hyperlinkAuditingEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setHyperlinkAuditingEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_hyperlink_auditing_enabled', on)

  @overload(bool)
  def setErrorPageEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setErrorPageEnabled(bool on)':
    sets whether a page of Chromium's own is shown where one cannot be
    loaded. The signal 'errorPageEnabledChanged' is sent where that is
    another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setErrorPageEnabled(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_error_page_enabled', on)

  @overload(bool)
  def setPluginsEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setPluginsEnabled(bool on)':
    sets whether plugins run in a page. The signal 'pluginsEnabledChanged' is
    sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPluginsEnabled(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_plugins_enabled', on)

  @overload(bool)
  def setFullScreenSupportEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setFullScreenSupportEnabled(bool on)': sets
    whether a page may ask to fill the screen. The signal
    'fullScreenSupportEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setFullScreenSupportEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_full_screen_support_enabled', on)

  @overload(bool)
  def setScreenCaptureEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setScreenCaptureEnabled(bool
    on)': sets whether a page may ask to record the screen. The signal
    'screenCaptureEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setScreenCaptureEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_screen_capture_enabled', on)

  @overload(bool)
  def setWebGLEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setWebGLEnabled(bool on)': sets
    whether a page may draw by WebGL. The signal 'webGLEnabledChanged' is
    sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setWebGLEnabled(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_web_glenabled', on)

  @overload(bool)
  def setAccelerated2dCanvasEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setAccelerated2dCanvasEnabled(bool on)': sets
    whether a canvas of two dimensions is drawn by OpenGL. The signal
    'accelerated2dCanvasEnabledChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setAccelerated2dCanvasEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_accelerated2d_canvas_enabled', on)

  @overload(bool)
  def setAutoLoadIconsForPage(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setAutoLoadIconsForPage(bool
    on)': sets whether the icon of a page is loaded with it. The signal
    'autoLoadIconsForPageChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setAutoLoadIconsForPage(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_auto_load_icons_for_page', on)

  @overload(bool)
  def setTouchIconsEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setTouchIconsEnabled(bool on)':
    sets whether the icons made for touch screens are taken. The signal
    'touchIconsEnabledChanged' is sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setTouchIconsEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_touch_icons_enabled', on)

  @overload(bool)
  def setFocusOnNavigationEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setFocusOnNavigationEnabled(bool on)': sets
    whether the view gets the keyboard as a page is loaded. The signal
    'focusOnNavigationEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setFocusOnNavigationEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_focus_on_navigation_enabled', on)

  @overload(bool)
  def setPrintElementBackgrounds(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setPrintElementBackgrounds(bool
    on)': sets whether the backgrounds of a page are printed. The signal
    'printElementBackgroundsChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPrintElementBackgrounds(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_print_element_backgrounds', on)

  @overload(bool)
  def setAllowRunningInsecureContent(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setAllowRunningInsecureContent(bool on)': sets
    whether a page of HTTPS may run scripts that come by HTTP. The signal
    'allowRunningInsecureContentChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setAllowRunningInsecureContent(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_allow_running_insecure_content', on)

  @overload(bool)
  def setAllowGeolocationOnInsecureOrigins(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setAllowGeolocationOnInsecureOrigins(bool on)':
    sets whether a page that did not come by HTTPS may ask where the user is.
    The signal 'allowGeolocationOnInsecureOriginsChanged' is sent where that
    is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void
    #      QQuickWebEngineSettings::setAllowGeolocationOnInsecureOrigins(bool
    #      on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_allow_geolocation_on_insecure_origins',
        on)

  @overload(bool)
  def setAllowWindowActivationFromJavaScript(self, on: bool) -> None:
    """
    Calls Qt's 'void setAllowWindowActivationFromJavaScript(bool on)': sets
    whether a script may bring its window to the front by 'window.focus()'.
    The signal 'allowWindowActivationFromJavaScriptChanged' is sent where
    that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void setAllowWindowActivationFromJavaScript(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_allow_window_activation', on)

  @overload(bool)
  def setShowScrollBars(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setShowScrollBars(bool on)':
    sets whether scroll bars are shown. The signal 'showScrollBarsChanged' is
    sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setShowScrollBars(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_show_scroll_bars', on)

  @overload(bool)
  def setPlaybackRequiresUserGesture(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setPlaybackRequiresUserGesture(bool on)': sets
    whether sounds and films wait until the user did something in the page.
    The signal 'playbackRequiresUserGestureChanged' is sent where that is
    another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPlaybackRequiresUserGesture(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_playback_requires_user_gesture', on)

  @overload(bool)
  def setWebRTCPublicInterfacesOnly(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setWebRTCPublicInterfacesOnly(bool on)': sets
    whether WebRTC goes by the public addresses of this computer alone. The
    signal 'webRTCPublicInterfacesOnlyChanged' is sent where that is another
    one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setWebRTCPublicInterfacesOnly(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_web_rtcpublic_interfaces_only', on)

  @overload(bool)
  def setJavascriptCanPaste(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setJavascriptCanPaste(bool
    on)': sets whether a script may read the clipboard. It does so only where
    'javascriptCanAccessClipboard()' is true as well. The signal
    'javascriptCanPasteChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setJavascriptCanPaste(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_javascript_can_paste', on)

  @overload(bool)
  def setDnsPrefetchEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setDnsPrefetchEnabled(bool
    on)': sets whether the servers behind the links of a page are looked up
    ahead of a click. The signal 'dnsPrefetchEnabledChanged' is sent where
    that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setDnsPrefetchEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_dns_prefetch_enabled', on)

  @overload(bool)
  def setPdfViewerEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setPdfViewerEnabled(bool on)':
    sets whether a PDF is shown in the view, not downloaded. The signal
    'pdfViewerEnabledChanged' is sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPdfViewerEnabled(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_pdf_viewer_enabled', on)

  @overload(bool)
  def setNavigateOnDropEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setNavigateOnDropEnabled(bool
    on)': sets whether an address dropped on the view is loaded. The signal
    'navigateOnDropEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setNavigateOnDropEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_navigate_on_drop_enabled', on)

  @overload(bool)
  def setReadingFromCanvasEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setReadingFromCanvasEnabled(bool on)': sets
    whether a script may read what is drawn on a canvas. The signal
    'readingFromCanvasEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setReadingFromCanvasEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_reading_from_canvas_enabled', on)

  @overload(bool)
  def setForceDarkMode(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setForceDarkMode(bool on)':
    sets whether every page is drawn dark. The signal 'forceDarkModeChanged'
    is sent where that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setForceDarkMode(bool on)
    self.uglySide.call('ritual_cute_web_settings_set_force_dark_mode', on)

  @overload(bool)
  def setScrollAnimatorEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setScrollAnimatorEnabled(bool
    on)': sets whether scrolling is animated. The signal
    'scrollAnimatorEnabledChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setScrollAnimatorEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_scroll_animator_enabled', on)

  @overload(bool)
  def setPrintHeaderAndFooter(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setPrintHeaderAndFooter(bool
    on)': sets whether the address, the title, the date and the number of the
    page are printed at its top and bottom. The signal
    'printHeaderAndFooterChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPrintHeaderAndFooter(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_print_header_and_footer', on)

  @overload(bool)
  def setPreferCSSMarginsForPrinting(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setPreferCSSMarginsForPrinting(bool on)': sets
    whether the margins a page sets itself are taken in printing. The signal
    'preferCSSMarginsForPrintingChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setPreferCSSMarginsForPrinting(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_prefer_cssmargins_for_printing', on)

  @overload(bool)
  def setTouchEventsApiEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setTouchEventsApiEnabled(bool
    on)': sets whether a script has the functions for touches, as
    'ontouchstart'. The signal 'touchEventsApiEnabledChanged' is sent where
    that is another one than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setTouchEventsApiEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_touch_events_api_enabled', on)

  @overload(bool)
  def setBackForwardCacheEnabled(self, on: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setBackForwardCacheEnabled(bool
    on)': sets whether pages are kept to go back and forward quickly. The
    signal 'backForwardCacheEnabledChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setBackForwardCacheEnabled(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_back_forward_cache_enabled', on)

  @overload(bool)
  def setTrimAccessibilityIdentifiers(self, on: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineSettings::setTrimAccessibilityIdentifiers(bool on)': sets
    whether the 'id' of an element of a page stands alone in its
    'QAccessible.Identifier', without the elements it is in. The signal
    'trimAccessibilityIdentifiersChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineSettings::setTrimAccessibilityIdentifiers(bool on)
    self.uglySide.call(
        'ritual_cute_web_settings_set_trim_accessibility_identifiers', on)

  @overload(str)
  def setDefaultTextEncoding(self, encoding: str) -> None:
    """
    Calls Qt's 'void QQuickWebEngineSettings::setDefaultTextEncoding(QString
    encoding)': sets the encoding of a page that names none. The signal
    'defaultTextEncodingChanged' is sent where that is another one than
    before.

    Parameters
    ----------

    encoding : str
      As 'utf-8'. Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickWebEngineSettings::setDefaultTextEncoding(QString encoding)
    self.uglySide.call(
        'ritual_cute_web_settings_set_default_text_encoding', encoding)

  @overload(UnknownUrlSchemePolicy)
  def setUnknownUrlSchemePolicy(
      self,
      policy: UnknownUrlSchemePolicy,
  ) -> None:
    """
    Calls Qt's 'void setUnknownUrlSchemePolicy(UnknownUrlSchemePolicy
    policy)': sets what becomes of an address Chromium does not know, as
    'mailto:'. The signal 'unknownUrlSchemePolicyChanged' is sent where that
    is another one than before.

    Parameters
    ----------

    policy : UnknownUrlSchemePolicy
      Passed on as its number.
    """
    #  void setUnknownUrlSchemePolicy(UnknownUrlSchemePolicy policy)
    self.uglySide.call(
        'ritual_cute_web_settings_set_unknown_url_scheme_policy',
        policy.value)

  @overload(ImageAnimationPolicy)
  def setImageAnimationPolicy(self, policy: ImageAnimationPolicy) -> None:
    """
    Calls Qt's 'void setImageAnimationPolicy(ImageAnimationPolicy policy)':
    sets whether a picture that moves does so: always, once, or never. The
    signal 'imageAnimationPolicyChanged' is sent where that is another one
    than before.

    Parameters
    ----------

    policy : ImageAnimationPolicy
      Passed on as its number.
    """
    #  void setImageAnimationPolicy(ImageAnimationPolicy policy)
    self.uglySide.call(
        'ritual_cute_web_settings_set_image_animation_policy', policy.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def autoLoadImagesChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::autoLoadImagesChanged()': the signal
    sent as 'autoLoadImages()' is another one.
    """
    Signal.emitThroughMeta(self, 'autoLoadImagesChanged')

  def javascriptEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::javascriptEnabledChanged()': the
    signal sent as 'javascriptEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'javascriptEnabledChanged')

  def javascriptCanOpenWindowsChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::javascriptCanOpenWindowsChanged()':
    the signal sent as 'javascriptCanOpenWindows()' is another one.
    """
    Signal.emitThroughMeta(self, 'javascriptCanOpenWindowsChanged')

  def javascriptCanAccessClipboardChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::javascriptCanAccessClipboardChanged()': the
    signal sent as 'javascriptCanAccessClipboard()' is another one.
    """
    Signal.emitThroughMeta(self, 'javascriptCanAccessClipboardChanged')

  def linksIncludedInFocusChainChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::linksIncludedInFocusChainChanged()':
    the signal sent as 'linksIncludedInFocusChain()' is another one.
    """
    Signal.emitThroughMeta(self, 'linksIncludedInFocusChainChanged')

  def localStorageEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::localStorageEnabledChanged()': the
    signal sent as 'localStorageEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'localStorageEnabledChanged')

  def localContentCanAccessRemoteUrlsChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::localContentCanAccessRemoteUrlsChanged()': the
    signal sent as 'localContentCanAccessRemoteUrls()' is another one.
    """
    Signal.emitThroughMeta(self, 'localContentCanAccessRemoteUrlsChanged')

  def spatialNavigationEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::spatialNavigationEnabledChanged()':
    the signal sent as 'spatialNavigationEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'spatialNavigationEnabledChanged')

  def localContentCanAccessFileUrlsChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::localContentCanAccessFileUrlsChanged()': the
    signal sent as 'localContentCanAccessFileUrls()' is another one.
    """
    Signal.emitThroughMeta(self, 'localContentCanAccessFileUrlsChanged')

  def hyperlinkAuditingEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::hyperlinkAuditingEnabledChanged()':
    the signal sent as 'hyperlinkAuditingEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'hyperlinkAuditingEnabledChanged')

  def errorPageEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::errorPageEnabledChanged()': the
    signal sent as 'errorPageEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'errorPageEnabledChanged')

  def pluginsEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::pluginsEnabledChanged()': the signal
    sent as 'pluginsEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'pluginsEnabledChanged')

  def fullScreenSupportEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::fullScreenSupportEnabledChanged()':
    the signal sent as 'fullScreenSupportEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'fullScreenSupportEnabledChanged')

  def screenCaptureEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::screenCaptureEnabledChanged()': the
    signal sent as 'screenCaptureEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'screenCaptureEnabledChanged')

  def webGLEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::webGLEnabledChanged()': the signal
    sent as 'webGLEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'webGLEnabledChanged')

  def accelerated2dCanvasEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::accelerated2dCanvasEnabledChanged()':
    the signal sent as 'accelerated2dCanvasEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'accelerated2dCanvasEnabledChanged')

  def autoLoadIconsForPageChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::autoLoadIconsForPageChanged()': the
    signal sent as 'autoLoadIconsForPage()' is another one.
    """
    Signal.emitThroughMeta(self, 'autoLoadIconsForPageChanged')

  def touchIconsEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::touchIconsEnabledChanged()': the
    signal sent as 'touchIconsEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'touchIconsEnabledChanged')

  def focusOnNavigationEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::focusOnNavigationEnabledChanged()':
    the signal sent as 'focusOnNavigationEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'focusOnNavigationEnabledChanged')

  def printElementBackgroundsChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::printElementBackgroundsChanged()':
    the signal sent as 'printElementBackgrounds()' is another one.
    """
    Signal.emitThroughMeta(self, 'printElementBackgroundsChanged')

  def allowRunningInsecureContentChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::allowRunningInsecureContentChanged()': the
    signal sent as 'allowRunningInsecureContent()' is another one.
    """
    Signal.emitThroughMeta(self, 'allowRunningInsecureContentChanged')

  def allowGeolocationOnInsecureOriginsChanged(self) -> None:
    """
    Qt's 'void allowGeolocationOnInsecureOriginsChanged()': the signal sent
    as 'allowGeolocationOnInsecureOrigins()' is another one.
    """
    Signal.emitThroughMeta(self, 'allowGeolocationOnInsecureOriginsChanged')

  def allowWindowActivationFromJavaScriptChanged(self) -> None:
    """
    Qt's 'void allowWindowActivationFromJavaScriptChanged()': the signal sent
    as 'allowWindowActivationFromJavaScript()' is another one.
    """
    Signal.emitThroughMeta(
        self, 'allowWindowActivationFromJavaScriptChanged')

  def showScrollBarsChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::showScrollBarsChanged()': the signal
    sent as 'showScrollBars()' is another one.
    """
    Signal.emitThroughMeta(self, 'showScrollBarsChanged')

  def playbackRequiresUserGestureChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::playbackRequiresUserGestureChanged()': the
    signal sent as 'playbackRequiresUserGesture()' is another one.
    """
    Signal.emitThroughMeta(self, 'playbackRequiresUserGestureChanged')

  def webRTCPublicInterfacesOnlyChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::webRTCPublicInterfacesOnlyChanged()':
    the signal sent as 'webRTCPublicInterfacesOnly()' is another one.
    """
    Signal.emitThroughMeta(self, 'webRTCPublicInterfacesOnlyChanged')

  def javascriptCanPasteChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::javascriptCanPasteChanged()': the
    signal sent as 'javascriptCanPaste()' is another one.
    """
    Signal.emitThroughMeta(self, 'javascriptCanPasteChanged')

  def dnsPrefetchEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::dnsPrefetchEnabledChanged()': the
    signal sent as 'dnsPrefetchEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'dnsPrefetchEnabledChanged')

  def pdfViewerEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::pdfViewerEnabledChanged()': the
    signal sent as 'pdfViewerEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'pdfViewerEnabledChanged')

  def navigateOnDropEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::navigateOnDropEnabledChanged()': the
    signal sent as 'navigateOnDropEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'navigateOnDropEnabledChanged')

  def readingFromCanvasEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::readingFromCanvasEnabledChanged()':
    the signal sent as 'readingFromCanvasEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'readingFromCanvasEnabledChanged')

  def forceDarkModeChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::forceDarkModeChanged()': the signal
    sent as 'forceDarkMode()' is another one.
    """
    Signal.emitThroughMeta(self, 'forceDarkModeChanged')

  def scrollAnimatorEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::scrollAnimatorEnabledChanged()': the
    signal sent as 'scrollAnimatorEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'scrollAnimatorEnabledChanged')

  def printHeaderAndFooterChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::printHeaderAndFooterChanged()': the
    signal sent as 'printHeaderAndFooter()' is another one.
    """
    Signal.emitThroughMeta(self, 'printHeaderAndFooterChanged')

  def preferCSSMarginsForPrintingChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::preferCSSMarginsForPrintingChanged()': the
    signal sent as 'preferCSSMarginsForPrinting()' is another one.
    """
    Signal.emitThroughMeta(self, 'preferCSSMarginsForPrintingChanged')

  def touchEventsApiEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::touchEventsApiEnabledChanged()': the
    signal sent as 'touchEventsApiEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'touchEventsApiEnabledChanged')

  def backForwardCacheEnabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::backForwardCacheEnabledChanged()':
    the signal sent as 'backForwardCacheEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'backForwardCacheEnabledChanged')

  def trimAccessibilityIdentifiersChanged(self) -> None:
    """
    Qt's 'void
    QQuickWebEngineSettings::trimAccessibilityIdentifiersChanged()': the
    signal sent as 'trimAccessibilityIdentifiers()' is another one.
    """
    Signal.emitThroughMeta(self, 'trimAccessibilityIdentifiersChanged')

  def defaultTextEncodingChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::defaultTextEncodingChanged()': the
    signal sent as 'defaultTextEncoding()' is another one.
    """
    Signal.emitThroughMeta(self, 'defaultTextEncodingChanged')

  def unknownUrlSchemePolicyChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::unknownUrlSchemePolicyChanged()': the
    signal sent as 'unknownUrlSchemePolicy()' is another one.
    """
    Signal.emitThroughMeta(self, 'unknownUrlSchemePolicyChanged')

  def imageAnimationPolicyChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineSettings::imageAnimationPolicyChanged()': the
    signal sent as 'imageAnimationPolicy()' is another one.
    """
    Signal.emitThroughMeta(self, 'imageAnimationPolicyChanged')
