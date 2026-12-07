//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbustrayicon_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbustrayicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDBusTrayImage::~QDBusTrayImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusTrayImageD1Ev(QDBusTrayImage *self) {
  delete self;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/qicon.h>

//  QDBusTrayImage::QDBusTrayImage()
extern "C" Q_DECL_EXPORT
QDBusTrayImage *ritual_ZN14QDBusTrayImageC1Ev() {
  return new QDBusTrayImage();
}

//  QDBusTrayImage::QDBusTrayImage(const QDBusTrayImage &other)
extern "C" Q_DECL_EXPORT
QDBusTrayImage *ritual_ZN14QDBusTrayImageC1ERKS_(
    const QDBusTrayImage *other) {
  return new QDBusTrayImage(*other);
}

//  reads the data member QIcon QDBusTrayImage::ico
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_14QDBusTrayImage3ico(QDBusTrayImage *self) {
  return &self->ico;
}

//  writes the data member QIcon QDBusTrayImage::ico
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusTrayImage3ico(
    QDBusTrayImage *self,
    const QIcon *value) {
  self->ico = *value;
}

//  reads the data member qreal QDBusTrayImage::dpr
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QDBusTrayImage3dpr(QDBusTrayImage *self) {
  return self->dpr;
}

//  writes the data member qreal QDBusTrayImage::dpr
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusTrayImage3dpr(QDBusTrayImage *self, qreal value) {
  self->dpr = value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  the QMetaType of QDBusTrayImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusTrayImage() {
  return new QMetaType(QMetaType::fromType<QDBusTrayImage>());
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
