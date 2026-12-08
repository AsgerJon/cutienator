//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetatype.h>

//  QQuick3DObject::ItemChangeData::ItemChangeData(QQuick3DObject *v)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1EPS_(
    QQuick3DObject *v) {
  return new QQuick3DObject::ItemChangeData(v);
}

//  QQuick3DObject::ItemChangeData::ItemChangeData(qreal v)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1Ed(
    qreal v) {
  return new QQuick3DObject::ItemChangeData(v);
}

//  QQuick3DObject::ItemChangeData::ItemChangeData(bool v)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1Eb(
    bool v) {
  return new QQuick3DObject::ItemChangeData(v);
}

//  QQuick3DObject::ItemChangeData::ItemChangeData(const
//      QQuick3DObject::ItemChangeData &other)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1ERKS0_(
    const QQuick3DObject::ItemChangeData *other) {
  return new QQuick3DObject::ItemChangeData(*other);
}

//  QQuick3DObject::ItemChangeData::~ItemChangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuick3DObject14ItemChangeDataD1Ev(
    QQuick3DObject::ItemChangeData *self) {
  delete self;
}

//  reads the data member QQuick3DObject *
//      QQuick3DObject::ItemChangeData::item
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_14QQuick3DObject14ItemChangeData4item(
    QQuick3DObject::ItemChangeData *self) {
  return self->item;
}

//  writes the data member QQuick3DObject *
//      QQuick3DObject::ItemChangeData::item
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DObject14ItemChangeData4item(
    QQuick3DObject::ItemChangeData *self,
    QQuick3DObject *value) {
  self->item = value;
}

//  reads the data member qreal QQuick3DObject::ItemChangeData::realValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuick3DObject14ItemChangeData9realValue(
    QQuick3DObject::ItemChangeData *self) {
  return self->realValue;
}

//  writes the data member qreal QQuick3DObject::ItemChangeData::realValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DObject14ItemChangeData9realValue(
    QQuick3DObject::ItemChangeData *self,
    qreal value) {
  self->realValue = value;
}

//  reads the data member bool QQuick3DObject::ItemChangeData::boolValue
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuick3DObject14ItemChangeData9boolValue(
    QQuick3DObject::ItemChangeData *self) {
  return self->boolValue;
}

//  writes the data member bool QQuick3DObject::ItemChangeData::boolValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DObject14ItemChangeData9boolValue(
    QQuick3DObject::ItemChangeData *self,
    bool value) {
  self->boolValue = value;
}

//  the QMetaType of QQuick3DObject::ItemChangeData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObject_ItemChangeData() {
  return new QMetaType(QMetaType::fromType<QQuick3DObject::ItemChangeData>());
}
