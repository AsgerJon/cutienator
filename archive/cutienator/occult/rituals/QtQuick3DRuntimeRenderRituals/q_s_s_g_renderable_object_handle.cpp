//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle()
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectHandle *ritual_ZN26QSSGRenderableObjectHandleC1Ev() {
  return new QSSGRenderableObjectHandle();
}

//  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(QSSGRenderableObje
//      ct *o, float camDistSq, QSSGRenderNodeTag tag)
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectHandle *ritual_ZN26QSSGRenderableObjectHandleC1EP20QSSGRenderableObjectf14QSSGRenderFlag(
    QSSGRenderableObject *o,
    float camDistSq,
    const QSSGRenderFlag *tag) {
  return new QSSGRenderableObjectHandle(o, camDistSq, *tag);
}

//  QSSGRenderableObjectHandle::~QSSGRenderableObjectHandle()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderableObjectHandleD1Ev(
    QSSGRenderableObjectHandle *self) {
  delete self;
}

//  QList<QSSGRenderableObjectHandle>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_list_make_QSSGRenderableObjectHandle() {
  return new QList<QSSGRenderableObjectHandle>();
}

//  void QList<QSSGRenderableObjectHandle>::append(const
//      QSSGRenderableObjectHandle &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderableObjectHandle(
    QList<QSSGRenderableObjectHandle> *self,
    const QSSGRenderableObjectHandle *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderableObjectHandle>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderableObjectHandle(
    const QList<QSSGRenderableObjectHandle> *self) {
  return self->size();
}

//  const QSSGRenderableObjectHandle
//      &QList<QSSGRenderableObjectHandle>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectHandle *ritual_list_at_QSSGRenderableObjectHandle(
    const QList<QSSGRenderableObjectHandle> *self,
    long long index) {
  return new QSSGRenderableObjectHandle(self->at(index));
}

//  QList<QSSGRenderableObjectHandle>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderableObjectHandle(
    QList<QSSGRenderableObjectHandle> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderableObjectHandle::QSSGRenderableObjectHandle(const
//      QSSGRenderableObjectHandle &other)
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectHandle *ritual_ZN26QSSGRenderableObjectHandleC1ERKS_(
    const QSSGRenderableObjectHandle *other) {
  return new QSSGRenderableObjectHandle(*other);
}

//  reads the data member QSSGRenderableObject *
//      QSSGRenderableObjectHandle::obj
extern "C" Q_DECL_EXPORT
QSSGRenderableObject *ritual_get_26QSSGRenderableObjectHandle3obj(
    QSSGRenderableObjectHandle *self) {
  return self->obj;
}

//  writes the data member QSSGRenderableObject *
//      QSSGRenderableObjectHandle::obj
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGRenderableObjectHandle3obj(
    QSSGRenderableObjectHandle *self,
    QSSGRenderableObject *value) {
  self->obj = value;
}

//  reads the data member float QSSGRenderableObjectHandle::cameraDistanceSq
extern "C" Q_DECL_EXPORT
float ritual_get_26QSSGRenderableObjectHandle16cameraDistanceSq(
    QSSGRenderableObjectHandle *self) {
  return self->cameraDistanceSq;
}

//  writes the data member float QSSGRenderableObjectHandle::cameraDistanceSq
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGRenderableObjectHandle16cameraDistanceSq(
    QSSGRenderableObjectHandle *self,
    float value) {
  self->cameraDistanceSq = value;
}

//  reads the data member QSSGRenderNodeTag QSSGRenderableObjectHandle::tag
extern "C" Q_DECL_EXPORT
QSSGRenderFlag *ritual_get_26QSSGRenderableObjectHandle3tag(
    QSSGRenderableObjectHandle *self) {
  return &self->tag;
}

//  writes the data member QSSGRenderNodeTag QSSGRenderableObjectHandle::tag
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGRenderableObjectHandle3tag(
    QSSGRenderableObjectHandle *self,
    const QSSGRenderFlag *value) {
  self->tag = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderableObjectHandle, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderableObjectHandle() {
  return new QMetaType(QMetaType::fromType<QSSGRenderableObjectHandle>());
}

//  the QMetaType of QList<QSSGRenderableObjectHandle>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderableObjectHandle() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderableObjectHandle>>());
}

//  the QMetaSequence of QList<QSSGRenderableObjectHandle>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderableObjectHandle() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderableObjectHandle>>());
}
