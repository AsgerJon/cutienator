//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QSSGDebugDrawSystem::VertexData::VertexData()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::VertexData *ritual_ZN19QSSGDebugDrawSystem10VertexDataC1Ev() {
  return new QSSGDebugDrawSystem::VertexData();
}

//  reads the data member QVector3D QSSGDebugDrawSystem::VertexData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem10VertexData8position(
    QSSGDebugDrawSystem::VertexData *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QSSGDebugDrawSystem::VertexData::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10VertexData8position(
    QSSGDebugDrawSystem::VertexData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D QSSGDebugDrawSystem::VertexData::color
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem10VertexData5color(
    QSSGDebugDrawSystem::VertexData *self) {
  return &self->color;
}

//  writes the data member QVector3D QSSGDebugDrawSystem::VertexData::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem10VertexData5color(
    QSSGDebugDrawSystem::VertexData *self,
    const QVector3D *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QSSGDebugDrawSystem::VertexData::~VertexData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem10VertexDataD1Ev(
    QSSGDebugDrawSystem::VertexData *self) {
  delete self;
}

//  QList<QSSGDebugDrawSystem::VertexData>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::VertexData> *ritual_list_make_QSSGDebugDrawSystem__VertexData() {
  return new QList<QSSGDebugDrawSystem::VertexData>();
}

//  void QList<QSSGDebugDrawSystem::VertexData>::append(const
//      QSSGDebugDrawSystem::VertexData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGDebugDrawSystem__VertexData(
    QList<QSSGDebugDrawSystem::VertexData> *self,
    const QSSGDebugDrawSystem::VertexData *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGDebugDrawSystem::VertexData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGDebugDrawSystem__VertexData(
    const QList<QSSGDebugDrawSystem::VertexData> *self) {
  return self->size();
}

//  const QSSGDebugDrawSystem::VertexData
//      &QList<QSSGDebugDrawSystem::VertexData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::VertexData *ritual_list_at_QSSGDebugDrawSystem__VertexData(
    const QList<QSSGDebugDrawSystem::VertexData> *self,
    long long index) {
  return new QSSGDebugDrawSystem::VertexData(self->at(index));
}

//  QList<QSSGDebugDrawSystem::VertexData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGDebugDrawSystem__VertexData(
    QList<QSSGDebugDrawSystem::VertexData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDebugDrawSystem::VertexData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDebugDrawSystem_VertexData() {
  return new QMetaType(QMetaType::fromType<QSSGDebugDrawSystem::VertexData>());
}

//  the QMetaType of QList<QSSGDebugDrawSystem::VertexData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGDebugDrawSystem__VertexData() {
  return new QMetaType(QMetaType::fromType<QList<QSSGDebugDrawSystem::VertexData>>());
}

//  the QMetaSequence of QList<QSSGDebugDrawSystem::VertexData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGDebugDrawSystem__VertexData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGDebugDrawSystem::VertexData>>());
}
