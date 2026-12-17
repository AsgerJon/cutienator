//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineSettings in
//  QtWebEngineQuick/private/qquickwebenginesettings_p.h. Its objects are
//  Qt's, and a QQuickWebEngineView hands them out: an eldritch class. What
//  it has is read, set and called by the names its meta object gives, so
//  nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  bool QQuickWebEngineSettings::autoLoadImages() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_auto_load_images(const QObject *self) {
  return self->property("autoLoadImages").toBool();
}

//  bool QQuickWebEngineSettings::javascriptEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_javascript_enabled(const QObject *self) {
  return self->property("javascriptEnabled").toBool();
}

//  bool QQuickWebEngineSettings::javascriptCanOpenWindows() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_javascript_can_open_windows(
    const QObject *self) {
  return self->property("javascriptCanOpenWindows").toBool();
}

//  bool QQuickWebEngineSettings::javascriptCanAccessClipboard() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_javascript_can_access_clipboard(
    const QObject *self) {
  return self->property("javascriptCanAccessClipboard").toBool();
}

//  bool QQuickWebEngineSettings::linksIncludedInFocusChain() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_links_included_in_focus_chain(
    const QObject *self) {
  return self->property("linksIncludedInFocusChain").toBool();
}

//  bool QQuickWebEngineSettings::localStorageEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_local_storage_enabled(const QObject *self) {
  return self->property("localStorageEnabled").toBool();
}

//  bool QQuickWebEngineSettings::localContentCanAccessRemoteUrls() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_local_content_can_access_remote_urls(
    const QObject *self) {
  return self->property("localContentCanAccessRemoteUrls").toBool();
}

//  bool QQuickWebEngineSettings::spatialNavigationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_spatial_navigation_enabled(
    const QObject *self) {
  return self->property("spatialNavigationEnabled").toBool();
}

//  bool QQuickWebEngineSettings::localContentCanAccessFileUrls() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_local_content_can_access_file_urls(
    const QObject *self) {
  return self->property("localContentCanAccessFileUrls").toBool();
}

//  bool QQuickWebEngineSettings::hyperlinkAuditingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_hyperlink_auditing_enabled(
    const QObject *self) {
  return self->property("hyperlinkAuditingEnabled").toBool();
}

//  bool QQuickWebEngineSettings::errorPageEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_error_page_enabled(const QObject *self) {
  return self->property("errorPageEnabled").toBool();
}

//  bool QQuickWebEngineSettings::pluginsEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_plugins_enabled(const QObject *self) {
  return self->property("pluginsEnabled").toBool();
}

//  bool QQuickWebEngineSettings::fullScreenSupportEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_full_screen_support_enabled(
    const QObject *self) {
  return self->property("fullScreenSupportEnabled").toBool();
}

//  bool QQuickWebEngineSettings::screenCaptureEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_screen_capture_enabled(const QObject *self) {
  return self->property("screenCaptureEnabled").toBool();
}

//  bool QQuickWebEngineSettings::webGLEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_web_glenabled(const QObject *self) {
  return self->property("webGLEnabled").toBool();
}

//  bool QQuickWebEngineSettings::accelerated2dCanvasEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_accelerated2d_canvas_enabled(
    const QObject *self) {
  return self->property("accelerated2dCanvasEnabled").toBool();
}

//  bool QQuickWebEngineSettings::autoLoadIconsForPage() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_auto_load_icons_for_page(const QObject *self) {
  return self->property("autoLoadIconsForPage").toBool();
}

//  bool QQuickWebEngineSettings::touchIconsEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_touch_icons_enabled(const QObject *self) {
  return self->property("touchIconsEnabled").toBool();
}

//  bool QQuickWebEngineSettings::focusOnNavigationEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_focus_on_navigation_enabled(
    const QObject *self) {
  return self->property("focusOnNavigationEnabled").toBool();
}

//  bool QQuickWebEngineSettings::printElementBackgrounds() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_print_element_backgrounds(
    const QObject *self) {
  return self->property("printElementBackgrounds").toBool();
}

//  bool QQuickWebEngineSettings::allowRunningInsecureContent() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_allow_running_insecure_content(
    const QObject *self) {
  return self->property("allowRunningInsecureContent").toBool();
}

//  bool QQuickWebEngineSettings::allowGeolocationOnInsecureOrigins() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_allow_geolocation_on_insecure_origins(
    const QObject *self) {
  return self->property("allowGeolocationOnInsecureOrigins").toBool();
}

//  bool QQuickWebEngineSettings::allowWindowActivationFromJavaScript() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_allow_window_activation(const QObject *self) {
  return self->property("allowWindowActivationFromJavaScript").toBool();
}

//  bool QQuickWebEngineSettings::showScrollBars() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_show_scroll_bars(const QObject *self) {
  return self->property("showScrollBars").toBool();
}

//  bool QQuickWebEngineSettings::playbackRequiresUserGesture() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_playback_requires_user_gesture(
    const QObject *self) {
  return self->property("playbackRequiresUserGesture").toBool();
}

//  bool QQuickWebEngineSettings::webRTCPublicInterfacesOnly() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_web_rtcpublic_interfaces_only(
    const QObject *self) {
  return self->property("webRTCPublicInterfacesOnly").toBool();
}

//  bool QQuickWebEngineSettings::javascriptCanPaste() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_javascript_can_paste(const QObject *self) {
  return self->property("javascriptCanPaste").toBool();
}

//  bool QQuickWebEngineSettings::dnsPrefetchEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_dns_prefetch_enabled(const QObject *self) {
  return self->property("dnsPrefetchEnabled").toBool();
}

//  bool QQuickWebEngineSettings::pdfViewerEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_pdf_viewer_enabled(const QObject *self) {
  return self->property("pdfViewerEnabled").toBool();
}

//  bool QQuickWebEngineSettings::navigateOnDropEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_navigate_on_drop_enabled(const QObject *self) {
  return self->property("navigateOnDropEnabled").toBool();
}

//  bool QQuickWebEngineSettings::readingFromCanvasEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_reading_from_canvas_enabled(
    const QObject *self) {
  return self->property("readingFromCanvasEnabled").toBool();
}

//  bool QQuickWebEngineSettings::forceDarkMode() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_force_dark_mode(const QObject *self) {
  return self->property("forceDarkMode").toBool();
}

//  bool QQuickWebEngineSettings::scrollAnimatorEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_scroll_animator_enabled(const QObject *self) {
  return self->property("scrollAnimatorEnabled").toBool();
}

//  bool QQuickWebEngineSettings::printHeaderAndFooter() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_print_header_and_footer(const QObject *self) {
  return self->property("printHeaderAndFooter").toBool();
}

//  bool QQuickWebEngineSettings::preferCSSMarginsForPrinting() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_prefer_cssmargins_for_printing(
    const QObject *self) {
  return self->property("preferCSSMarginsForPrinting").toBool();
}

//  bool QQuickWebEngineSettings::touchEventsApiEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_touch_events_api_enabled(const QObject *self) {
  return self->property("touchEventsApiEnabled").toBool();
}

//  bool QQuickWebEngineSettings::backForwardCacheEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_back_forward_cache_enabled(
    const QObject *self) {
  return self->property("backForwardCacheEnabled").toBool();
}

//  bool QQuickWebEngineSettings::trimAccessibilityIdentifiers() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_settings_trim_accessibility_identifiers(
    const QObject *self) {
  return self->property("trimAccessibilityIdentifiers").toBool();
}

//  QString QQuickWebEngineSettings::defaultTextEncoding() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_settings_default_text_encoding(
    const QObject *self) {
  return new QString(self->property("defaultTextEncoding").value<QString>());
}

//  QQuickWebEngineSettings::UnknownUrlSchemePolicy
//      QQuickWebEngineSettings::unknownUrlSchemePolicy() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_settings_unknown_url_scheme_policy(const QObject *self) {
  return self->property("unknownUrlSchemePolicy").toInt();
}

//  QQuickWebEngineSettings::ImageAnimationPolicy
//      QQuickWebEngineSettings::imageAnimationPolicy() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_settings_image_animation_policy(const QObject *self) {
  return self->property("imageAnimationPolicy").toInt();
}

//  void QQuickWebEngineSettings::setAutoLoadImages(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_auto_load_images(
    QObject *self,
    bool value) {
  self->setProperty("autoLoadImages", value);
}

//  void QQuickWebEngineSettings::setJavascriptEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_javascript_enabled(
    QObject *self,
    bool value) {
  self->setProperty("javascriptEnabled", value);
}

//  void QQuickWebEngineSettings::setJavascriptCanOpenWindows(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_javascript_can_open_windows(
    QObject *self,
    bool value) {
  self->setProperty("javascriptCanOpenWindows", value);
}

//  void QQuickWebEngineSettings::setJavascriptCanAccessClipboard(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_javascript_can_access_clipboard(
    QObject *self,
    bool value) {
  self->setProperty("javascriptCanAccessClipboard", value);
}

//  void QQuickWebEngineSettings::setLinksIncludedInFocusChain(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_links_included_in_focus_chain(
    QObject *self,
    bool value) {
  self->setProperty("linksIncludedInFocusChain", value);
}

//  void QQuickWebEngineSettings::setLocalStorageEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_local_storage_enabled(
    QObject *self,
    bool value) {
  self->setProperty("localStorageEnabled", value);
}

//  void QQuickWebEngineSettings::setLocalContentCanAccessRemoteUrls(bool
//      value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_local_content_can_access_remote_urls(
    QObject *self,
    bool value) {
  self->setProperty("localContentCanAccessRemoteUrls", value);
}

//  void QQuickWebEngineSettings::setSpatialNavigationEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_spatial_navigation_enabled(
    QObject *self,
    bool value) {
  self->setProperty("spatialNavigationEnabled", value);
}

//  void QQuickWebEngineSettings::setLocalContentCanAccessFileUrls(bool
//      value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_local_content_can_access_file_urls(
    QObject *self,
    bool value) {
  self->setProperty("localContentCanAccessFileUrls", value);
}

//  void QQuickWebEngineSettings::setHyperlinkAuditingEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_hyperlink_auditing_enabled(
    QObject *self,
    bool value) {
  self->setProperty("hyperlinkAuditingEnabled", value);
}

//  void QQuickWebEngineSettings::setErrorPageEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_error_page_enabled(
    QObject *self,
    bool value) {
  self->setProperty("errorPageEnabled", value);
}

//  void QQuickWebEngineSettings::setPluginsEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_plugins_enabled(
    QObject *self,
    bool value) {
  self->setProperty("pluginsEnabled", value);
}

//  void QQuickWebEngineSettings::setFullScreenSupportEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_full_screen_support_enabled(
    QObject *self,
    bool value) {
  self->setProperty("fullScreenSupportEnabled", value);
}

//  void QQuickWebEngineSettings::setScreenCaptureEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_screen_capture_enabled(
    QObject *self,
    bool value) {
  self->setProperty("screenCaptureEnabled", value);
}

//  void QQuickWebEngineSettings::setWebGLEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_web_glenabled(QObject *self, bool value) {
  self->setProperty("webGLEnabled", value);
}

//  void QQuickWebEngineSettings::setAccelerated2dCanvasEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_accelerated2d_canvas_enabled(
    QObject *self,
    bool value) {
  self->setProperty("accelerated2dCanvasEnabled", value);
}

//  void QQuickWebEngineSettings::setAutoLoadIconsForPage(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_auto_load_icons_for_page(
    QObject *self,
    bool value) {
  self->setProperty("autoLoadIconsForPage", value);
}

//  void QQuickWebEngineSettings::setTouchIconsEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_touch_icons_enabled(
    QObject *self,
    bool value) {
  self->setProperty("touchIconsEnabled", value);
}

//  void QQuickWebEngineSettings::setFocusOnNavigationEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_focus_on_navigation_enabled(
    QObject *self,
    bool value) {
  self->setProperty("focusOnNavigationEnabled", value);
}

//  void QQuickWebEngineSettings::setPrintElementBackgrounds(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_print_element_backgrounds(
    QObject *self,
    bool value) {
  self->setProperty("printElementBackgrounds", value);
}

//  void QQuickWebEngineSettings::setAllowRunningInsecureContent(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_allow_running_insecure_content(
    QObject *self,
    bool value) {
  self->setProperty("allowRunningInsecureContent", value);
}

//  void QQuickWebEngineSettings::setAllowGeolocationOnInsecureOrigins(bool
//      value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_allow_geolocation_on_insecure_origins(
    QObject *self,
    bool value) {
  self->setProperty("allowGeolocationOnInsecureOrigins", value);
}

//  void QQuickWebEngineSettings::setAllowWindowActivationFromJavaScript(bool
//      value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_allow_window_activation(
    QObject *self,
    bool value) {
  self->setProperty("allowWindowActivationFromJavaScript", value);
}

//  void QQuickWebEngineSettings::setShowScrollBars(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_show_scroll_bars(
    QObject *self,
    bool value) {
  self->setProperty("showScrollBars", value);
}

//  void QQuickWebEngineSettings::setPlaybackRequiresUserGesture(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_playback_requires_user_gesture(
    QObject *self,
    bool value) {
  self->setProperty("playbackRequiresUserGesture", value);
}

//  void QQuickWebEngineSettings::setWebRTCPublicInterfacesOnly(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_web_rtcpublic_interfaces_only(
    QObject *self,
    bool value) {
  self->setProperty("webRTCPublicInterfacesOnly", value);
}

//  void QQuickWebEngineSettings::setJavascriptCanPaste(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_javascript_can_paste(
    QObject *self,
    bool value) {
  self->setProperty("javascriptCanPaste", value);
}

//  void QQuickWebEngineSettings::setDnsPrefetchEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_dns_prefetch_enabled(
    QObject *self,
    bool value) {
  self->setProperty("dnsPrefetchEnabled", value);
}

//  void QQuickWebEngineSettings::setPdfViewerEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_pdf_viewer_enabled(
    QObject *self,
    bool value) {
  self->setProperty("pdfViewerEnabled", value);
}

//  void QQuickWebEngineSettings::setNavigateOnDropEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_navigate_on_drop_enabled(
    QObject *self,
    bool value) {
  self->setProperty("navigateOnDropEnabled", value);
}

//  void QQuickWebEngineSettings::setReadingFromCanvasEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_reading_from_canvas_enabled(
    QObject *self,
    bool value) {
  self->setProperty("readingFromCanvasEnabled", value);
}

//  void QQuickWebEngineSettings::setForceDarkMode(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_force_dark_mode(
    QObject *self,
    bool value) {
  self->setProperty("forceDarkMode", value);
}

//  void QQuickWebEngineSettings::setScrollAnimatorEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_scroll_animator_enabled(
    QObject *self,
    bool value) {
  self->setProperty("scrollAnimatorEnabled", value);
}

//  void QQuickWebEngineSettings::setPrintHeaderAndFooter(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_print_header_and_footer(
    QObject *self,
    bool value) {
  self->setProperty("printHeaderAndFooter", value);
}

//  void QQuickWebEngineSettings::setPreferCSSMarginsForPrinting(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_prefer_cssmargins_for_printing(
    QObject *self,
    bool value) {
  self->setProperty("preferCSSMarginsForPrinting", value);
}

//  void QQuickWebEngineSettings::setTouchEventsApiEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_touch_events_api_enabled(
    QObject *self,
    bool value) {
  self->setProperty("touchEventsApiEnabled", value);
}

//  void QQuickWebEngineSettings::setBackForwardCacheEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_back_forward_cache_enabled(
    QObject *self,
    bool value) {
  self->setProperty("backForwardCacheEnabled", value);
}

//  void QQuickWebEngineSettings::setTrimAccessibilityIdentifiers(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_trim_accessibility_identifiers(
    QObject *self,
    bool value) {
  self->setProperty("trimAccessibilityIdentifiers", value);
}

//  void QQuickWebEngineSettings::setDefaultTextEncoding(QString value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_default_text_encoding(
    QObject *self,
    const QString *value) {
  self->setProperty("defaultTextEncoding", *value);
}

//  void setUnknownUrlSchemePolicy(UnknownUrlSchemePolicy value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_unknown_url_scheme_policy(
    QObject *self,
    int value) {
  self->setProperty("unknownUrlSchemePolicy", value);
}

//  void
//      QQuickWebEngineSettings::setImageAnimationPolicy(ImageAnimationPolicy
//      value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_settings_set_image_animation_policy(
    QObject *self,
    int value) {
  self->setProperty("imageAnimationPolicy", value);
}
