//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandresource.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandresource.h>

//  void QWaylandResource::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandResource24qt_qmlMarker_uncreatableEv(
    QWaylandResource *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QWaylandResource::QWaylandResource()
extern "C" Q_DECL_EXPORT
QWaylandResource *ritual_ZN16QWaylandResourceC1Ev() {
  return new QWaylandResource();
}

//  QWaylandResource::QWaylandResource(wl_resource *resource)
extern "C" Q_DECL_EXPORT
QWaylandResource *ritual_ZN16QWaylandResourceC1EP11wl_resource(
    wl_resource *resource) {
  return new QWaylandResource(resource);
}

//  wl_resource *QWaylandResource::resource() const
extern "C" Q_DECL_EXPORT
wl_resource *ritual_ZNK16QWaylandResource8resourceEv(
    const QWaylandResource *self) {
  return self->resource();
}

//  QWaylandResource::~QWaylandResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandResourceD1Ev(QWaylandResource *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWaylandResource::QWaylandResource(const QWaylandResource &other)
extern "C" Q_DECL_EXPORT
QWaylandResource *ritual_ZN16QWaylandResourceC1ERKS_(
    const QWaylandResource *other) {
  return new QWaylandResource(*other);
}

//  reads the data member wl_resource * QWaylandResource::m_resource
extern "C" Q_DECL_EXPORT
wl_resource *ritual_get_16QWaylandResource10m_resource(
    QWaylandResource *self) {
  return self->m_resource;
}

//  writes the data member wl_resource * QWaylandResource::m_resource
extern "C" Q_DECL_EXPORT
void ritual_set_16QWaylandResource10m_resource(
    QWaylandResource *self,
    wl_resource *value) {
  self->m_resource = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWaylandResource, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandResource() {
  return new QMetaType(QMetaType::fromType<QWaylandResource>());
}

//  the meta-object moc wrote for QWaylandResource, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandResource() {
  return &QWaylandResource::staticMetaObject;
}
