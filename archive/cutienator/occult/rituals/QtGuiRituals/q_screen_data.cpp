//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qscreen_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qscreen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScreenData::~QScreenData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScreenDataD1Ev(QScreenData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QScreenData::QScreenData()
extern "C" Q_DECL_EXPORT
QScreenData *ritual_ZN11QScreenDataC1Ev() {
  return new QScreenData();
}

//  QScreenData::QScreenData(const QScreenData &other)
extern "C" Q_DECL_EXPORT
QScreenData *ritual_ZN11QScreenDataC1ERKS_(const QScreenData *other) {
  return new QScreenData(*other);
}

//  reads the data member QPlatformScreen * QScreenData::platformScreen
extern "C" Q_DECL_EXPORT
QPlatformScreen *ritual_get_11QScreenData14platformScreen(
    QScreenData *self) {
  return self->platformScreen;
}

//  writes the data member QPlatformScreen * QScreenData::platformScreen
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData14platformScreen(
    QScreenData *self,
    QPlatformScreen *value) {
  self->platformScreen = value;
}

//  reads the data member Qt::ScreenOrientation QScreenData::orientation
extern "C" Q_DECL_EXPORT
Qt::ScreenOrientation ritual_get_11QScreenData11orientation(
    QScreenData *self) {
  return self->orientation;
}

//  writes the data member Qt::ScreenOrientation QScreenData::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData11orientation(
    QScreenData *self,
    Qt::ScreenOrientation value) {
  self->orientation = value;
}

//  reads the data member Qt::ScreenOrientation
//      QScreenData::primaryOrientation
extern "C" Q_DECL_EXPORT
Qt::ScreenOrientation ritual_get_11QScreenData18primaryOrientation(
    QScreenData *self) {
  return self->primaryOrientation;
}

//  writes the data member Qt::ScreenOrientation
//      QScreenData::primaryOrientation
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData18primaryOrientation(
    QScreenData *self,
    Qt::ScreenOrientation value) {
  self->primaryOrientation = value;
}

//  reads the data member QRect QScreenData::geometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_11QScreenData8geometry(QScreenData *self) {
  return &self->geometry;
}

//  writes the data member QRect QScreenData::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData8geometry(
    QScreenData *self,
    const QRect *value) {
  self->geometry = *value;
}

//  reads the data member QRect QScreenData::availableGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_11QScreenData17availableGeometry(QScreenData *self) {
  return &self->availableGeometry;
}

//  writes the data member QRect QScreenData::availableGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData17availableGeometry(
    QScreenData *self,
    const QRect *value) {
  self->availableGeometry = *value;
}

//  reads the data member qreal QScreenData::refreshRate
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QScreenData11refreshRate(QScreenData *self) {
  return self->refreshRate;
}

//  writes the data member qreal QScreenData::refreshRate
extern "C" Q_DECL_EXPORT
void ritual_set_11QScreenData11refreshRate(QScreenData *self, qreal value) {
  self->refreshRate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScreenData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScreenData() {
  return new QMetaType(QMetaType::fromType<QScreenData>());
}
