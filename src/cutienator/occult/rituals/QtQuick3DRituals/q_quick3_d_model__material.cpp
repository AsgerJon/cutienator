//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DModel::Material::Material()
extern "C" Q_DECL_EXPORT
QQuick3DModel::Material *ritual_ZN13QQuick3DModel8MaterialC1Ev() {
  return new QQuick3DModel::Material();
}

//  reads the data member QQuick3DMaterial *
//      QQuick3DModel::Material::material
extern "C" Q_DECL_EXPORT
QQuick3DMaterial *ritual_get_13QQuick3DModel8Material8material(
    QQuick3DModel::Material *self) {
  return self->material;
}

//  writes the data member QQuick3DMaterial *
//      QQuick3DModel::Material::material
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuick3DModel8Material8material(
    QQuick3DModel::Material *self,
    QQuick3DMaterial *value) {
  self->material = value;
}

//  reads the data member bool QQuick3DModel::Material::refed
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQuick3DModel8Material5refed(
    QQuick3DModel::Material *self) {
  return self->refed;
}

//  writes the data member bool QQuick3DModel::Material::refed
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuick3DModel8Material5refed(
    QQuick3DModel::Material *self,
    bool value) {
  self->refed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QQuick3DModel::Material::~Material()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuick3DModel8MaterialD1Ev(QQuick3DModel::Material *self) {
  delete self;
}

//  QList<QQuick3DModel::Material>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DModel::Material> *ritual_list_make_QQuick3DModel__Material() {
  return new QList<QQuick3DModel::Material>();
}

//  void QList<QQuick3DModel::Material>::append(const QQuick3DModel::Material
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DModel__Material(
    QList<QQuick3DModel::Material> *self,
    const QQuick3DModel::Material *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DModel::Material>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DModel__Material(
    const QList<QQuick3DModel::Material> *self) {
  return self->size();
}

//  const QQuick3DModel::Material
//      &QList<QQuick3DModel::Material>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DModel::Material *ritual_list_at_QQuick3DModel__Material(
    const QList<QQuick3DModel::Material> *self,
    long long index) {
  return new QQuick3DModel::Material(self->at(index));
}

//  QList<QQuick3DModel::Material>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DModel__Material(
    QList<QQuick3DModel::Material> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DModel::Material, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DModel_Material() {
  return new QMetaType(QMetaType::fromType<QQuick3DModel::Material>());
}

//  the QMetaType of QList<QQuick3DModel::Material>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DModel__Material() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DModel::Material>>());
}

//  the QMetaSequence of QList<QQuick3DModel::Material>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DModel__Material() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DModel::Material>>());
}
