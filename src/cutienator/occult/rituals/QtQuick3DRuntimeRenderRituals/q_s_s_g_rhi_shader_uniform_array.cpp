//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiShaderUniformArray::~QSSGRhiShaderUniformArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRhiShaderUniformArrayD1Ev(
    QSSGRhiShaderUniformArray *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderUniformArray *ritual_ZN25QSSGRhiShaderUniformArrayC1Ev() {
  return new QSSGRhiShaderUniformArray();
}

//  QSSGRhiShaderUniformArray::QSSGRhiShaderUniformArray(const
//      QSSGRhiShaderUniformArray &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderUniformArray *ritual_ZN25QSSGRhiShaderUniformArrayC1ERKS_(
    const QSSGRhiShaderUniformArray *other) {
  return new QSSGRhiShaderUniformArray(*other);
}

//  reads the data member size_t QSSGRhiShaderUniformArray::typeSize
extern "C" Q_DECL_EXPORT
size_t ritual_get_25QSSGRhiShaderUniformArray8typeSize(
    QSSGRhiShaderUniformArray *self) {
  return self->typeSize;
}

//  writes the data member size_t QSSGRhiShaderUniformArray::typeSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiShaderUniformArray8typeSize(
    QSSGRhiShaderUniformArray *self,
    size_t value) {
  self->typeSize = value;
}

//  reads the data member size_t QSSGRhiShaderUniformArray::itemCount
extern "C" Q_DECL_EXPORT
size_t ritual_get_25QSSGRhiShaderUniformArray9itemCount(
    QSSGRhiShaderUniformArray *self) {
  return self->itemCount;
}

//  writes the data member size_t QSSGRhiShaderUniformArray::itemCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiShaderUniformArray9itemCount(
    QSSGRhiShaderUniformArray *self,
    size_t value) {
  self->itemCount = value;
}

//  reads the data member size_t QSSGRhiShaderUniformArray::offset
extern "C" Q_DECL_EXPORT
size_t ritual_get_25QSSGRhiShaderUniformArray6offset(
    QSSGRhiShaderUniformArray *self) {
  return self->offset;
}

//  writes the data member size_t QSSGRhiShaderUniformArray::offset
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiShaderUniformArray6offset(
    QSSGRhiShaderUniformArray *self,
    size_t value) {
  self->offset = value;
}

//  reads the data member size_t QSSGRhiShaderUniformArray::size
extern "C" Q_DECL_EXPORT
size_t ritual_get_25QSSGRhiShaderUniformArray4size(
    QSSGRhiShaderUniformArray *self) {
  return self->size;
}

//  writes the data member size_t QSSGRhiShaderUniformArray::size
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiShaderUniformArray4size(
    QSSGRhiShaderUniformArray *self,
    size_t value) {
  self->size = value;
}

//  reads the data member bool QSSGRhiShaderUniformArray::maybeExists
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRhiShaderUniformArray11maybeExists(
    QSSGRhiShaderUniformArray *self) {
  return self->maybeExists;
}

//  writes the data member bool QSSGRhiShaderUniformArray::maybeExists
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiShaderUniformArray11maybeExists(
    QSSGRhiShaderUniformArray *self,
    bool value) {
  self->maybeExists = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiShaderUniformArray, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiShaderUniformArray() {
  return new QMetaType(QMetaType::fromType<QSSGRhiShaderUniformArray>());
}
