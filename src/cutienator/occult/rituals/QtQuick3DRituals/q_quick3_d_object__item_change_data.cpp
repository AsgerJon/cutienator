//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3D/qquick3dobject.h>

//  QQuick3DObject::ItemChangeData::ItemChangeData(QQuick3DObject *v)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1EPS_(
    QQuick3DObject *v) {
  return new QQuick3DObject::ItemChangeData(v);
}

//  QQuick3DObject::ItemChangeData::ItemChangeData(QQuick3DSceneManager *v)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1EP20QQuick3DSceneManager(
    QQuick3DSceneManager *v) {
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

//  QQuick3DObject::ItemChangeData::~ItemChangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuick3DObject14ItemChangeDataD1Ev(
    QQuick3DObject::ItemChangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DObject::ItemChangeData::ItemChangeData(const
//      QQuick3DObject::ItemChangeData &other)
extern "C" Q_DECL_EXPORT
QQuick3DObject::ItemChangeData *ritual_ZN14QQuick3DObject14ItemChangeDataC1ERKS0_(
    const QQuick3DObject::ItemChangeData *other) {
  return new QQuick3DObject::ItemChangeData(*other);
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

//  reads the data member QQuick3DSceneManager *
//      QQuick3DObject::ItemChangeData::sceneManager
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager *ritual_get_14QQuick3DObject14ItemChangeData12sceneManager(
    QQuick3DObject::ItemChangeData *self) {
  return self->sceneManager;
}

//  writes the data member QQuick3DSceneManager *
//      QQuick3DObject::ItemChangeData::sceneManager
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DObject14ItemChangeData12sceneManager(
    QQuick3DObject::ItemChangeData *self,
    QQuick3DSceneManager *value) {
  self->sceneManager = value;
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DObject::ItemChangeData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObject_ItemChangeData() {
  return new QMetaType(QMetaType::fromType<QQuick3DObject::ItemChangeData>());
}
