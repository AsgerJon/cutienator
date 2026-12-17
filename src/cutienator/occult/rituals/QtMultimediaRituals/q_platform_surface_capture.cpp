//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformSurfaceCapture in
//  QtMultimedia/private/qplatformsurfacecapture_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformsurfacecapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpointer.h>
#include <QtCore/qstring.h>
#include <QtGui/qscreen.h>
#include <QtMultimedia/qcapturablewindow.h>

//  QPlatformSurfaceCapture::Error QPlatformSurfaceCapture::error() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_surface_capture_error(
    const QPlatformSurfaceCapture *self) {
  return static_cast<int>(self->error());
}

//  void QPlatformSurfaceCapture::setFrameRate(std::optional<qreal>
//      frameRate)
//  None is no address.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_set_frame_rate(
    QPlatformSurfaceCapture *self,
    const double *frameRate) {
  self->setFrameRate(
      frameRate ? std::optional<qreal>(*frameRate) : std::nullopt);
}

//  std::optional<qreal> QPlatformSurfaceCapture::frameRate() const
//  The number is left in 'out'; gives whether there is one.
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_surface_capture_frame_rate(
    const QPlatformSurfaceCapture *self,
    double *out) {
  const std::optional<qreal> found = self->frameRate();
  if (found) *out = *found;
  return found.has_value();
}

//  void QPlatformSurfaceCapture::setIgnoreCursor(bool ignore)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_set_ignore_cursor(
    QPlatformSurfaceCapture *self,
    bool ignore) {
  self->setIgnoreCursor(ignore);
}

//  bool QPlatformSurfaceCapture::ignoreCursor() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_surface_capture_ignore_cursor(
    const QPlatformSurfaceCapture *self) {
  return self->ignoreCursor();
}

//  void QPlatformSurfaceCapture::setIgnoreDropShadow(bool ignore)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_set_ignore_drop_shadow(
    QPlatformSurfaceCapture *self,
    bool ignore) {
  self->setIgnoreDropShadow(ignore);
}

//  bool QPlatformSurfaceCapture::ignoreDropShadow() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_surface_capture_ignore_drop_shadow(
    const QPlatformSurfaceCapture *self) {
  return self->ignoreDropShadow();
}

//  void
//      QPlatformSurfaceCapture::errorOccurred(QPlatformSurfaceCapture::Error
//      error, QString errorString)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_error_occurred(
    QPlatformSurfaceCapture *self,
    int error,
    const QString *errorString) {
  self->errorOccurred(
      static_cast<QPlatformSurfaceCapture::Error>(error), *errorString);
}

//  QPlatformSurfaceCapture::Source
//      QPlatformSurfaceCapture::source() const
//  Whether the source is a window; else it is a screen. Qt never changes
//  which of the two a capture has.
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_surface_capture_takes_window(
    const QPlatformSurfaceCapture *self) {
  return std::holds_alternative<QPlatformSurfaceCapture::WindowSource>(
      self->source());
}

//  QPlatformSurfaceCapture::ScreenSource
//      QPlatformSurfaceCapture::source<ScreenSource>() const
//  Nothing where no screen is set, or the source is a window.
extern "C" Q_DECL_EXPORT
QScreen *ritual_cute_platform_surface_capture_screen(
    const QPlatformSurfaceCapture *self) {
  const QPlatformSurfaceCapture::Source source = self->source();
  const auto *screen =
      std::get_if<QPlatformSurfaceCapture::ScreenSource>(&source);
  return screen ? screen->data() : nullptr;
}

//  QPlatformSurfaceCapture::WindowSource
//      QPlatformSurfaceCapture::source<WindowSource>() const
//  Gives a copy, which Python owns; nothing where the source is a screen.
extern "C" Q_DECL_EXPORT
QCapturableWindow *ritual_cute_platform_surface_capture_window(
    const QPlatformSurfaceCapture *self) {
  const QPlatformSurfaceCapture::Source source = self->source();
  const auto *window =
      std::get_if<QPlatformSurfaceCapture::WindowSource>(&source);
  return window ? new QCapturableWindow(*window) : nullptr;
}

//  void QPlatformSurfaceCapture::setSource(
//      QPlatformSurfaceCapture::Source source)
//  Python looks first that the capture takes screens.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_set_screen(
    QPlatformSurfaceCapture *self,
    QScreen *screen) {
  self->setSource(QPlatformSurfaceCapture::ScreenSource(screen));
}

//  void QPlatformSurfaceCapture::setSource(
//      QPlatformSurfaceCapture::Source source)
//  Python looks first that the capture takes windows.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_surface_capture_set_window(
    QPlatformSurfaceCapture *self,
    const QCapturableWindow *window) {
  self->setSource(QPlatformSurfaceCapture::WindowSource(*window));
}
