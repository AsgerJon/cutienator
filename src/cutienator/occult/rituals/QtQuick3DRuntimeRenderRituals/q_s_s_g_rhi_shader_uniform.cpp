//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiShaderUniform::~QSSGRhiShaderUniform()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRhiShaderUniformD1Ev(QSSGRhiShaderUniform *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiShaderUniform::QSSGRhiShaderUniform()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderUniform *ritual_ZN20QSSGRhiShaderUniformC1Ev() {
  return new QSSGRhiShaderUniform();
}

//  QSSGRhiShaderUniform::QSSGRhiShaderUniform(const QSSGRhiShaderUniform
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderUniform *ritual_ZN20QSSGRhiShaderUniformC1ERKS_(
    const QSSGRhiShaderUniform *other) {
  return new QSSGRhiShaderUniform(*other);
}

//  reads the data member size_t QSSGRhiShaderUniform::size
extern "C" Q_DECL_EXPORT
size_t ritual_get_20QSSGRhiShaderUniform4size(QSSGRhiShaderUniform *self) {
  return self->size;
}

//  writes the data member size_t QSSGRhiShaderUniform::size
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRhiShaderUniform4size(
    QSSGRhiShaderUniform *self,
    size_t value) {
  self->size = value;
}

//  reads the data member size_t QSSGRhiShaderUniform::offset
extern "C" Q_DECL_EXPORT
size_t ritual_get_20QSSGRhiShaderUniform6offset(QSSGRhiShaderUniform *self) {
  return self->offset;
}

//  writes the data member size_t QSSGRhiShaderUniform::offset
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRhiShaderUniform6offset(
    QSSGRhiShaderUniform *self,
    size_t value) {
  self->offset = value;
}

//  reads the data member bool QSSGRhiShaderUniform::maybeExists
extern "C" Q_DECL_EXPORT
bool ritual_get_20QSSGRhiShaderUniform11maybeExists(
    QSSGRhiShaderUniform *self) {
  return self->maybeExists;
}

//  writes the data member bool QSSGRhiShaderUniform::maybeExists
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRhiShaderUniform11maybeExists(
    QSSGRhiShaderUniform *self,
    bool value) {
  self->maybeExists = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiShaderUniform, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiShaderUniform() {
  return new QMetaType(QMetaType::fromType<QSSGRhiShaderUniform>());
}
