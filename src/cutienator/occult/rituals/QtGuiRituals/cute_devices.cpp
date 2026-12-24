//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P282): what a QPaintDevice is that Qt hands out, as 'painter.device()' of
//  a painter a delegate is lent. Most are a widget, a window or a printer,
//  which are QObjects too, and tell their class as such. So is each QSurface
//  of Qt.
#include <QtCore/qobject.h>
#include <QtGui/qpaintdevice.h>
#include <QtGui/qsurface.h>

//  The QObject a paint device is, or null for none.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_object_of_device(QPaintDevice *device) {
  return dynamic_cast<QObject *>(device);
}

//  The QObject a surface is, or null for none.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_object_of_surface(QSurface *surface) {
  return dynamic_cast<QObject *>(surface);
}
