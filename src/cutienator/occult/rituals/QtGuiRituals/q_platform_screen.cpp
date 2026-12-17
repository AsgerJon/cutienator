//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformScreen, an eldritch class: what Qt's platform has behind a
//  QScreen. Qt declares it in 'qpa/qplatformscreen.h' and hands out its
//  objects through its public 'QScreen::handle()'. The last five are those
//  of 'QList<QPlatformScreen *>', the list of them. The dev tooling writes
//  no ritual file for a class of that folder.
#include <QtGui/qpa/qplatformcursor.h>
#include <QtGui/qpa/qplatformscreen.h>
#include <QtCore/qlist.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolorspace.h>
#include <QtGui/qimage.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qscreen.h>
#include <QtGui/qtransform.h>
#include <QtGui/qwindow.h>

//  bool QPlatformScreen::isPlaceholder() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_screen_is_placeholder(
    const QPlatformScreen *self) {
  return self->isPlaceholder();
}

//  QPixmap QPlatformScreen::grabWindow(WId window, int x, int y, int width,
//      int height) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_cute_platform_screen_grab_window(
    const QPlatformScreen *self,
    WId window,
    int x,
    int y,
    int width,
    int height) {
  return new QPixmap(self->grabWindow(window, x, y, width, height));
}

//  QRect QPlatformScreen::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_screen_geometry(const QPlatformScreen *self) {
  return new QRect(self->geometry());
}

//  QRect QPlatformScreen::availableGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_screen_available_geometry(
    const QPlatformScreen *self) {
  return new QRect(self->availableGeometry());
}

//  int QPlatformScreen::depth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_depth(const QPlatformScreen *self) {
  return self->depth();
}

//  QImage::Format QPlatformScreen::format() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_format(const QPlatformScreen *self) {
  return static_cast<int>(self->format());
}

//  QColorSpace QPlatformScreen::colorSpace() const
extern "C" Q_DECL_EXPORT
QColorSpace *ritual_cute_platform_screen_color_space(
    const QPlatformScreen *self) {
  return new QColorSpace(self->colorSpace());
}

//  QSizeF QPlatformScreen::physicalSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_cute_platform_screen_physical_size(
    const QPlatformScreen *self) {
  return new QSizeF(self->physicalSize());
}

//  QDpi QPlatformScreen::logicalDpi() const
//  A 'QDpi' is a 'std::pair<qreal, qreal>': the two numbers are left in
//  'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_logical_dpi(
    const QPlatformScreen *self,
    double *out) {
  const QDpi dpi = self->logicalDpi();
  out[0] = dpi.first;
  out[1] = dpi.second;
}

//  QDpi QPlatformScreen::logicalBaseDpi() const
//  A 'QDpi' is a 'std::pair<qreal, qreal>': the two numbers are left in
//  'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_logical_base_dpi(
    const QPlatformScreen *self,
    double *out) {
  const QDpi dpi = self->logicalBaseDpi();
  out[0] = dpi.first;
  out[1] = dpi.second;
}

//  qreal QPlatformScreen::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_platform_screen_device_pixel_ratio(
    const QPlatformScreen *self) {
  return self->devicePixelRatio();
}

//  qreal QPlatformScreen::refreshRate() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_platform_screen_refresh_rate(const QPlatformScreen *self) {
  return self->refreshRate();
}

//  Qt::ScreenOrientation QPlatformScreen::nativeOrientation() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_native_orientation(
    const QPlatformScreen *self) {
  return static_cast<int>(self->nativeOrientation());
}

//  Qt::ScreenOrientation QPlatformScreen::orientation() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_orientation(const QPlatformScreen *self) {
  return static_cast<int>(self->orientation());
}

//  QWindow *QPlatformScreen::topLevelAt(const QPoint &point) const
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_platform_screen_top_level_at(
    const QPlatformScreen *self,
    const QPoint *point) {
  return self->topLevelAt(*point);
}

//  QWindowList QPlatformScreen::windows() const
extern "C" Q_DECL_EXPORT
QList<QWindow *> *ritual_cute_platform_screen_windows(
    const QPlatformScreen *self) {
  return new QList<QWindow *>(self->windows());
}

//  QList<QPlatformScreen *> QPlatformScreen::virtualSiblings() const
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen *> *ritual_cute_platform_screen_virtual_siblings(
    const QPlatformScreen *self) {
  return new QList<QPlatformScreen *>(self->virtualSiblings());
}

//  const QPlatformScreen *QPlatformScreen::screenForPosition(const QPoint
//      &point) const
extern "C" Q_DECL_EXPORT
const QPlatformScreen *ritual_cute_platform_screen_screen_for_position(
    const QPlatformScreen *self,
    const QPoint *point) {
  return self->screenForPosition(*point);
}

//  QScreen *QPlatformScreen::screen() const
extern "C" Q_DECL_EXPORT
QScreen *ritual_cute_platform_screen_screen(const QPlatformScreen *self) {
  return self->screen();
}

//  static QPlatformScreen *QPlatformScreen::platformScreenForWindow(const
//      QWindow *window)
extern "C" Q_DECL_EXPORT
QPlatformScreen *ritual_cute_platform_screen_platform_screen_for_window(
    const QWindow *window) {
  return QPlatformScreen::platformScreenForWindow(window);
}

//  QString QPlatformScreen::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_screen_name(const QPlatformScreen *self) {
  return new QString(self->name());
}

//  QString QPlatformScreen::manufacturer() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_screen_manufacturer(
    const QPlatformScreen *self) {
  return new QString(self->manufacturer());
}

//  QString QPlatformScreen::model() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_screen_model(const QPlatformScreen *self) {
  return new QString(self->model());
}

//  QString QPlatformScreen::serialNumber() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_screen_serial_number(
    const QPlatformScreen *self) {
  return new QString(self->serialNumber());
}

//  QPlatformCursor *QPlatformScreen::cursor() const
extern "C" Q_DECL_EXPORT
QPlatformCursor *ritual_cute_platform_screen_cursor(
    const QPlatformScreen *self) {
  return self->cursor();
}

//  QPlatformScreen::SubpixelAntialiasingType
//      QPlatformScreen::subpixelAntialiasingTypeHint() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_subpixel_antialiasing_type_hint(
    const QPlatformScreen *self) {
  return static_cast<int>(self->subpixelAntialiasingTypeHint());
}

//  QPlatformScreen::PowerState QPlatformScreen::powerState() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_power_state(const QPlatformScreen *self) {
  return static_cast<int>(self->powerState());
}

//  void QPlatformScreen::setPowerState(PowerState state)
//  Turns a real screen off where Qt's platform does that.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_set_power_state(
    QPlatformScreen *self,
    int state) {
  self->setPowerState(static_cast<QPlatformScreen::PowerState>(state));
}

//  QList<QPlatformScreen::Mode> QPlatformScreen::modes() const
//  The rituals of that list are in q_platform_screen__mode.cpp.
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen::Mode> *ritual_cute_platform_screen_modes(
    const QPlatformScreen *self) {
  return new QList<QPlatformScreen::Mode>(self->modes());
}

//  int QPlatformScreen::currentMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_current_mode(const QPlatformScreen *self) {
  return self->currentMode();
}

//  int QPlatformScreen::preferredMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_preferred_mode(const QPlatformScreen *self) {
  return self->preferredMode();
}

//  static int QPlatformScreen::angleBetween(Qt::ScreenOrientation a,
//      Qt::ScreenOrientation b)
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_screen_angle_between(int a, int b) {
  return QPlatformScreen::angleBetween(
      static_cast<Qt::ScreenOrientation>(a),
      static_cast<Qt::ScreenOrientation>(b));
}

//  static QTransform QPlatformScreen::transformBetween(Qt::ScreenOrientation
//      a, Qt::ScreenOrientation b, const QRect &target)
extern "C" Q_DECL_EXPORT
QTransform *ritual_cute_platform_screen_transform_between(
    int a,
    int b,
    const QRect *target) {
  return new QTransform(QPlatformScreen::transformBetween(
      static_cast<Qt::ScreenOrientation>(a),
      static_cast<Qt::ScreenOrientation>(b),
      *target));
}

//  static QRect QPlatformScreen::mapBetween(Qt::ScreenOrientation a,
//      Qt::ScreenOrientation b, const QRect &rect)
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_screen_map_between(
    int a,
    int b,
    const QRect *rect) {
  return new QRect(QPlatformScreen::mapBetween(
      static_cast<Qt::ScreenOrientation>(a),
      static_cast<Qt::ScreenOrientation>(b),
      *rect));
}

//  static QDpi QPlatformScreen::overrideDpi(const QDpi &in)
//  A 'QDpi' is a 'std::pair<qreal, qreal>': the two numbers are left in
//  'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_override_dpi(
    double x,
    double y,
    double *out) {
  const QDpi dpi = QPlatformScreen::overrideDpi(QDpi(x, y));
  out[0] = dpi.first;
  out[1] = dpi.second;
}

//  QList<QPlatformScreen *>::QList()
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen *> *ritual_cute_platform_screen_list_make() {
  return new QList<QPlatformScreen *>();
}

//  the QMetaType of QList<QPlatformScreen *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_platform_screen_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QPlatformScreen *>>());
}

//  the QMetaSequence of QList<QPlatformScreen *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_platform_screen_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QPlatformScreen *>>());
}

//  void QList<QPlatformScreen *>::append(QPlatformScreen *value)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_list_add(
    QList<QPlatformScreen *> *self,
    QPlatformScreen *element) {
  self->append(element);
}

//  qsizetype QList<QPlatformScreen *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_screen_list_size(
    const QList<QPlatformScreen *> *self) {
  return self->size();
}

//  QPlatformScreen *QList<QPlatformScreen *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPlatformScreen *ritual_cute_platform_screen_list_at(
    const QList<QPlatformScreen *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QPlatformScreen *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_list_drop(QList<QPlatformScreen *> *self) {
  delete self;
}
