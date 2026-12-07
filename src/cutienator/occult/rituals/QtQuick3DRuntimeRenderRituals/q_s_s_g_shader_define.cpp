//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDefine::~QSSGShaderDefine()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGShaderDefineD1Ev(QSSGShaderDefine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGShaderDefine::QSSGShaderDefine()
extern "C" Q_DECL_EXPORT
QSSGShaderDefine *ritual_ZN16QSSGShaderDefineC1Ev() {
  return new QSSGShaderDefine();
}

//  QSSGShaderDefine::QSSGShaderDefine(const QSSGShaderDefine &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDefine *ritual_ZN16QSSGShaderDefineC1ERKS_(
    const QSSGShaderDefine *other) {
  return new QSSGShaderDefine(*other);
}

//  reads the data member QByteArray QSSGShaderDefine::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGShaderDefine4name(QSSGShaderDefine *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGShaderDefine::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGShaderDefine4name(
    QSSGShaderDefine *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray QSSGShaderDefine::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGShaderDefine5value(QSSGShaderDefine *self) {
  return &self->value;
}

//  writes the data member QByteArray QSSGShaderDefine::value
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGShaderDefine5value(
    QSSGShaderDefine *self,
    const QByteArray *value) {
  self->value = *value;
}

//  QList<QSSGShaderDefine>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGShaderDefine> *ritual_list_make_QSSGShaderDefine() {
  return new QList<QSSGShaderDefine>();
}

//  void QList<QSSGShaderDefine>::append(const QSSGShaderDefine &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGShaderDefine(
    QList<QSSGShaderDefine> *self,
    const QSSGShaderDefine *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGShaderDefine>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGShaderDefine(
    const QList<QSSGShaderDefine> *self) {
  return self->size();
}

//  const QSSGShaderDefine &QList<QSSGShaderDefine>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGShaderDefine *ritual_list_at_QSSGShaderDefine(
    const QList<QSSGShaderDefine> *self,
    long long index) {
  return new QSSGShaderDefine(self->at(index));
}

//  QList<QSSGShaderDefine>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGShaderDefine(QList<QSSGShaderDefine> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDefine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDefine() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDefine>());
}

//  the QMetaType of QList<QSSGShaderDefine>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGShaderDefine() {
  return new QMetaType(QMetaType::fromType<QList<QSSGShaderDefine>>());
}

//  the QMetaSequence of QList<QSSGShaderDefine>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGShaderDefine() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGShaderDefine>>());
}
