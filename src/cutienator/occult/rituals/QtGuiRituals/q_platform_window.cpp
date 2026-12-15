//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformWindow, an eldritch class: what Qt's platform has behind a
//  QWindow. Qt declares it in 'qpa/qplatformwindow.h' and hands out its
//  objects through its public 'QWindow::handle()'. 'format', 'surface' and
//  'screen' have theirs in q_platform_surface.cpp: the first and the last
//  are virtual, so those run the window's own. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/qpa/qplatformwindow.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qmargins.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qregion.h>
#include <QtGui/qscreen.h>
#include <QtGui/qwindow.h>

//  void QPlatformWindow::initialize()
//  Qt calls it itself, once, for a window it makes.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_initialize(QPlatformWindow *self) {
  self->initialize();
}

//  QWindow *QPlatformWindow::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_platform_window_window(const QPlatformWindow *self) {
  return self->window();
}

//  QPlatformWindow *QPlatformWindow::parent() const
extern "C" Q_DECL_EXPORT
QPlatformWindow *ritual_cute_platform_window_parent(
    const QPlatformWindow *self) {
  return self->parent();
}

//  void QPlatformWindow::setGeometry(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_geometry(
    QPlatformWindow *self,
    const QRect *rect) {
  self->setGeometry(*rect);
}

//  QRect QPlatformWindow::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_window_geometry(const QPlatformWindow *self) {
  return new QRect(self->geometry());
}

//  QRect QPlatformWindow::normalGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_window_normal_geometry(
    const QPlatformWindow *self) {
  return new QRect(self->normalGeometry());
}

//  QMargins QPlatformWindow::frameMargins() const
extern "C" Q_DECL_EXPORT
QMargins *ritual_cute_platform_window_frame_margins(
    const QPlatformWindow *self) {
  return new QMargins(self->frameMargins());
}

//  QMargins QPlatformWindow::safeAreaMargins() const
extern "C" Q_DECL_EXPORT
QMargins *ritual_cute_platform_window_safe_area_margins(
    const QPlatformWindow *self) {
  return new QMargins(self->safeAreaMargins());
}

//  void QPlatformWindow::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_visible(
    QPlatformWindow *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QPlatformWindow::setWindowFlags(Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_window_flags(
    QPlatformWindow *self,
    int flags) {
  self->setWindowFlags(Qt::WindowFlags::fromInt(flags));
}

//  void QPlatformWindow::setWindowState(Qt::WindowStates state)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_window_state(
    QPlatformWindow *self,
    int state) {
  self->setWindowState(Qt::WindowStates::fromInt(state));
}

//  WId QPlatformWindow::winId() const
extern "C" Q_DECL_EXPORT
WId ritual_cute_platform_window_win_id(const QPlatformWindow *self) {
  return self->winId();
}

//  void QPlatformWindow::setParent(const QPlatformWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_parent(
    QPlatformWindow *self,
    const QPlatformWindow *window) {
  self->setParent(window);
}

//  void QPlatformWindow::setWindowTitle(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_window_title(
    QPlatformWindow *self,
    const QString *title) {
  self->setWindowTitle(*title);
}

//  QString QPlatformWindow::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_window_window_title(
    const QPlatformWindow *self) {
  return new QString(self->windowTitle());
}

//  void QPlatformWindow::setWindowFilePath(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_window_file_path(
    QPlatformWindow *self,
    const QString *title) {
  self->setWindowFilePath(*title);
}

//  void QPlatformWindow::setWindowIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_window_icon(
    QPlatformWindow *self,
    const QIcon *icon) {
  self->setWindowIcon(*icon);
}

//  bool QPlatformWindow::close()
//  The window may be gone once it has run.
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_close(QPlatformWindow *self) {
  return self->close();
}

//  void QPlatformWindow::raise()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_raise(QPlatformWindow *self) {
  self->raise();
}

//  void QPlatformWindow::lower()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_lower(QPlatformWindow *self) {
  self->lower();
}

//  bool QPlatformWindow::isExposed() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_exposed(const QPlatformWindow *self) {
  return self->isExposed();
}

//  bool QPlatformWindow::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_active(const QPlatformWindow *self) {
  return self->isActive();
}

//  bool QPlatformWindow::isAncestorOf(const QPlatformWindow *child) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_ancestor_of(
    const QPlatformWindow *self,
    const QPlatformWindow *child) {
  return self->isAncestorOf(child);
}

//  bool QPlatformWindow::isEmbedded() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_embedded(const QPlatformWindow *self) {
  return self->isEmbedded();
}

//  bool QPlatformWindow::isForeignWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_foreign_window(
    const QPlatformWindow *self) {
  return self->isForeignWindow();
}

//  QPoint QPlatformWindow::mapToGlobal(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_platform_window_map_to_global(
    const QPlatformWindow *self,
    const QPoint *pos) {
  return new QPoint(self->mapToGlobal(*pos));
}

//  QPointF QPlatformWindow::mapToGlobalF(const QPointF &pos) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_platform_window_map_to_global_f(
    const QPlatformWindow *self,
    const QPointF *pos) {
  return new QPointF(self->mapToGlobalF(*pos));
}

//  QPoint QPlatformWindow::mapFromGlobal(const QPoint &pos) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_platform_window_map_from_global(
    const QPlatformWindow *self,
    const QPoint *pos) {
  return new QPoint(self->mapFromGlobal(*pos));
}

//  QPointF QPlatformWindow::mapFromGlobalF(const QPointF &pos) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_platform_window_map_from_global_f(
    const QPlatformWindow *self,
    const QPointF *pos) {
  return new QPointF(self->mapFromGlobalF(*pos));
}

//  void QPlatformWindow::propagateSizeHints()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_propagate_size_hints(
    QPlatformWindow *self) {
  self->propagateSizeHints();
}

//  void QPlatformWindow::setOpacity(qreal level)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_opacity(
    QPlatformWindow *self,
    double level) {
  self->setOpacity(level);
}

//  void QPlatformWindow::setMask(const QRegion &region)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_mask(
    QPlatformWindow *self,
    const QRegion *region) {
  self->setMask(*region);
}

//  void QPlatformWindow::requestActivateWindow()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_request_activate_window(
    QPlatformWindow *self) {
  self->requestActivateWindow();
}

//  void
//      QPlatformWindow::handleContentOrientationChange(Qt::ScreenOrientation
//      orientation)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_handle_content_orientation_change(
    QPlatformWindow *self,
    int orientation) {
  self->handleContentOrientationChange(
      static_cast<Qt::ScreenOrientation>(orientation));
}

//  qreal QPlatformWindow::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_platform_window_device_pixel_ratio(
    const QPlatformWindow *self) {
  return self->devicePixelRatio();
}

//  bool QPlatformWindow::setKeyboardGrabEnabled(bool grab)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_set_keyboard_grab_enabled(
    QPlatformWindow *self,
    bool grab) {
  return self->setKeyboardGrabEnabled(grab);
}

//  bool QPlatformWindow::setMouseGrabEnabled(bool grab)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_set_mouse_grab_enabled(
    QPlatformWindow *self,
    bool grab) {
  return self->setMouseGrabEnabled(grab);
}

//  bool QPlatformWindow::setWindowModified(bool modified)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_set_window_modified(
    QPlatformWindow *self,
    bool modified) {
  return self->setWindowModified(modified);
}

//  bool QPlatformWindow::windowEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_window_event(
    QPlatformWindow *self,
    QEvent *event) {
  return self->windowEvent(event);
}

//  bool QPlatformWindow::startSystemResize(Qt::Edges edges)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_start_system_resize(
    QPlatformWindow *self,
    int edges) {
  return self->startSystemResize(Qt::Edges::fromInt(edges));
}

//  bool QPlatformWindow::startSystemMove()
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_start_system_move(QPlatformWindow *self) {
  return self->startSystemMove();
}

//  void QPlatformWindow::setFrameStrutEventsEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_frame_strut_events_enabled(
    QPlatformWindow *self,
    bool enabled) {
  self->setFrameStrutEventsEnabled(enabled);
}

//  bool QPlatformWindow::frameStrutEventsEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_frame_strut_events_enabled(
    const QPlatformWindow *self) {
  return self->frameStrutEventsEnabled();
}

//  void QPlatformWindow::setAlertState(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_set_alert_state(
    QPlatformWindow *self,
    bool enabled) {
  self->setAlertState(enabled);
}

//  bool QPlatformWindow::isAlertState() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_is_alert_state(
    const QPlatformWindow *self) {
  return self->isAlertState();
}

//  void QPlatformWindow::invalidateSurface()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_invalidate_surface(QPlatformWindow *self) {
  self->invalidateSurface();
}

//  static QRect QPlatformWindow::initialGeometry(const QWindow *w, const
//      QRect &initialGeometry, int defaultWidth, int defaultHeight, const
//      QScreen **resultingScreenReturn)
//  The address of the screen Qt chose is left in 'resultingScreenReturn',
//  which Python made for it.
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_window_initial_geometry(
    const QWindow *w,
    const QRect *initialGeometry,
    int defaultWidth,
    int defaultHeight,
    const QScreen **resultingScreenReturn) {
  *resultingScreenReturn = nullptr;
  return new QRect(QPlatformWindow::initialGeometry(
      w, *initialGeometry, defaultWidth, defaultHeight,
      resultingScreenReturn));
}

//  void QPlatformWindow::requestUpdate()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_request_update(QPlatformWindow *self) {
  self->requestUpdate();
}

//  bool QPlatformWindow::hasPendingUpdateRequest() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_has_pending_update_request(
    const QPlatformWindow *self) {
  return self->hasPendingUpdateRequest();
}

//  void QPlatformWindow::deliverUpdateRequest()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_window_deliver_update_request(
    QPlatformWindow *self) {
  self->deliverUpdateRequest();
}

//  bool QPlatformWindow::allowsIndependentThreadedRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_window_allows_independent_threaded_rendering(
    const QPlatformWindow *self) {
  return self->allowsIndependentThreadedRendering();
}

//  QSize QPlatformWindow::windowMinimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_window_window_minimum_size(
    const QPlatformWindow *self) {
  return new QSize(self->windowMinimumSize());
}

//  QSize QPlatformWindow::windowMaximumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_window_window_maximum_size(
    const QPlatformWindow *self) {
  return new QSize(self->windowMaximumSize());
}

//  QSize QPlatformWindow::windowBaseSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_window_window_base_size(
    const QPlatformWindow *self) {
  return new QSize(self->windowBaseSize());
}

//  QSize QPlatformWindow::windowSizeIncrement() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_window_window_size_increment(
    const QPlatformWindow *self) {
  return new QSize(self->windowSizeIncrement());
}

//  QRect QPlatformWindow::windowGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_window_window_geometry(
    const QPlatformWindow *self) {
  return new QRect(self->windowGeometry());
}

//  QRect QPlatformWindow::windowFrameGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_window_window_frame_geometry(
    const QPlatformWindow *self) {
  return new QRect(self->windowFrameGeometry());
}

//  QRectF QPlatformWindow::windowClosestAcceptableGeometry(const QRectF
//      &nativeRect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_cute_platform_window_window_closest_acceptable_geometry(
    const QPlatformWindow *self,
    const QRectF *nativeRect) {
  return new QRectF(self->windowClosestAcceptableGeometry(*nativeRect));
}

//  static QRectF QPlatformWindow::closestAcceptableGeometry(const QWindow
//      *w, const QRectF &nativeRect)
extern "C" Q_DECL_EXPORT
QRectF *ritual_cute_platform_window_closest_acceptable_geometry(
    const QWindow *w,
    const QRectF *nativeRect) {
  return new QRectF(QPlatformWindow::closestAcceptableGeometry(
      w, *nativeRect));
}
