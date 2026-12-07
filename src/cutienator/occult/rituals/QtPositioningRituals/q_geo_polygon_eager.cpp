//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopolygon_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopolygon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeopolygon.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qlist.h>

//  QGeoPolygonEager::QGeoPolygonEager()
extern "C" Q_DECL_EXPORT
QGeoPolygonEager *ritual_ZN16QGeoPolygonEagerC1Ev() {
  return new QGeoPolygonEager();
}

//  QGeoPolygonEager::QGeoPolygonEager(const QList<QGeoCoordinate> &path)
extern "C" Q_DECL_EXPORT
QGeoPolygonEager *ritual_ZN16QGeoPolygonEagerC1ERK5QListI14QGeoCoordinateE(
    const QList<QGeoCoordinate> *path) {
  return new QGeoPolygonEager(*path);
}

//  QGeoPolygonEager::QGeoPolygonEager(const QGeoPolygon &other)
extern "C" Q_DECL_EXPORT
QGeoPolygonEager *ritual_ZN16QGeoPolygonEagerC1ERK11QGeoPolygon(
    const QGeoPolygon *other) {
  return new QGeoPolygonEager(*other);
}

//  QGeoPolygonEager::QGeoPolygonEager(const QGeoShape &other)
extern "C" Q_DECL_EXPORT
QGeoPolygonEager *ritual_ZN16QGeoPolygonEagerC1ERK9QGeoShape(
    const QGeoShape *other) {
  return new QGeoPolygonEager(*other);
}

//  QGeoPolygonEager::~QGeoPolygonEager()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPolygonEagerD1Ev(QGeoPolygonEager *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoPolygonEager::QGeoPolygonEager(const QGeoPolygonEager &other)
extern "C" Q_DECL_EXPORT
QGeoPolygonEager *ritual_ZN16QGeoPolygonEagerC1ERKS_(
    const QGeoPolygonEager *other) {
  return new QGeoPolygonEager(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPolygonEager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPolygonEager() {
  return new QMetaType(QMetaType::fromType<QGeoPolygonEager>());
}

//  the meta-object moc wrote for QGeoPolygonEager, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoPolygonEager() {
  return &QGeoPolygonEager::staticMetaObject;
}
