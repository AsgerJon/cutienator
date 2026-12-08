//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandresource.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandresource.h>
#include <QtCore/qmetatype.h>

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

//  QWaylandResource::QWaylandResource(const QWaylandResource &other)
extern "C" Q_DECL_EXPORT
QWaylandResource *ritual_ZN16QWaylandResourceC1ERKS_(
    const QWaylandResource *other) {
  return new QWaylandResource(*other);
}

//  QWaylandResource::~QWaylandResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandResourceD1Ev(QWaylandResource *self) {
  delete self;
}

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
