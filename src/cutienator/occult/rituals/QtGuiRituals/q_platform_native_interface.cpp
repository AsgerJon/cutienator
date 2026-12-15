//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformNativeInterface, an eldritch class: what Qt's platform has of
//  the system's own, as the connection to X11. Qt declares it in
//  'qpa/qplatformnativeinterface.h' and hands out its one object in
//  'QGuiApplication::platformNativeInterface()'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/qpa/qplatformnativeinterface.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtGui/qbackingstore.h>
#include <QtGui/qcursor.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/qpa/qplatformwindow.h>
#include <QtGui/qscreen.h>
#include <QtGui/qwindow.h>

//  static QString QPlatformNativeInterface::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_native_interface_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformNativeInterface::tr(s, c, n));
}

//  void *QPlatformNativeInterface::nativeResourceForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_integration(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return self->nativeResourceForIntegration(*resource);
}

#ifndef QT_NO_OPENGL
//  void *QPlatformNativeInterface::nativeResourceForContext(const QByteArray
//      &resource, QOpenGLContext *context)
//  Qt's platforms for X11 and Wayland read what the platform has behind the
//  context without looking, and those for Windows and a bare console answer
//  nullptr where 'create()' has made none: so does this one everywhere.
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_context(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QOpenGLContext *context) {
  if (!context->handle()) return nullptr;
  return self->nativeResourceForContext(*resource, context);
}
#endif  // QT_NO_OPENGL

//  void *QPlatformNativeInterface::nativeResourceForScreen(const QByteArray
//      &resource, QScreen *screen)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_screen(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QScreen *screen) {
  return self->nativeResourceForScreen(*resource, screen);
}

//  void *QPlatformNativeInterface::nativeResourceForWindow(const QByteArray
//      &resource, QWindow *window)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_window(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QWindow *window) {
  return self->nativeResourceForWindow(*resource, window);
}

//  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
//      QByteArray &resource, QBackingStore *backingStore)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_backing_store(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QBackingStore *backingStore) {
  return self->nativeResourceForBackingStore(*resource, backingStore);
}

#ifndef QT_NO_CURSOR
//  void *QPlatformNativeInterface::nativeResourceForCursor(const QByteArray
//      &resource, const QCursor &cursor)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_resource_for_cursor(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    const QCursor *cursor) {
  return self->nativeResourceForCursor(*resource, *cursor);
}
#endif  // QT_NO_CURSOR

//  NativeResourceForIntegrationFunction
//      QPlatformNativeInterface::nativeResourceFunctionForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_function_for_integration(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForIntegration(*resource));
}

//  NativeResourceForContextFunction
//      QPlatformNativeInterface::nativeResourceFunctionForContext(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_function_for_context(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForContext(*resource));
}

//  NativeResourceForScreenFunction
//      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_function_for_screen(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForScreen(*resource));
}

//  NativeResourceForWindowFunction
//      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_function_for_window(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForWindow(*resource));
}

//  NativeResourceForBackingStoreFunction
//      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_function_for_backing_store(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForBackingStore(*resource));
}

//  QFunctionPointer QPlatformNativeInterface::platformFunction(const
//      QByteArray &function) const
extern "C" Q_DECL_EXPORT
void *ritual_cute_native_interface_platform_function(
    const QPlatformNativeInterface *self,
    const QByteArray *function) {
  return reinterpret_cast<void *>(self->platformFunction(*function));
}

//  QVariantMap QPlatformNativeInterface::windowProperties(QPlatformWindow
//      *window) const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_cute_native_interface_window_properties(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window) {
  return new QMap<QString, QVariant>(self->windowProperties(window));
}

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_native_interface_window_property(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name) {
  return new QVariant(self->windowProperty(window, *name));
}

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name, const QVariant &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_native_interface_window_property_or(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *defaultValue) {
  return new QVariant(self->windowProperty(window, *name, *defaultValue));
}

//  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow
//      *window, const QString &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_native_interface_set_window_property(
    QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *value) {
  self->setWindowProperty(window, *name, *value);
}

//  void QPlatformNativeInterface::windowPropertyChanged(QPlatformWindow
//      *window, const QString &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_cute_native_interface_window_property_changed(
    QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *propertyName) {
  self->windowPropertyChanged(window, *propertyName);
}
