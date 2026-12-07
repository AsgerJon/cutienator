//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QV4::CompiledData::TemplateObject::calculateSize(int size)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData14TemplateObject13calculateSizeEi(int size) {
  return QV4::CompiledData::TemplateObject::calculateSize(size);
}

//  size_t QV4::CompiledData::TemplateObject::align(size_t a)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN3QV412CompiledData14TemplateObject5alignEm(size_t a) {
  return QV4::CompiledData::TemplateObject::align(a);
}

//  const quint32_le *QV4::CompiledData::TemplateObject::stringTable() const
extern "C" Q_DECL_EXPORT
const quint32_le *ritual_ZNK3QV412CompiledData14TemplateObject11stringTableEv(
    const QV4::CompiledData::TemplateObject *self) {
  return self->stringTable();
}

//  uint QV4::CompiledData::TemplateObject::stringIndexAt(uint i) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV412CompiledData14TemplateObject13stringIndexAtEj(
    const QV4::CompiledData::TemplateObject *self,
    uint i) {
  return self->stringIndexAt(i);
}

//  uint QV4::CompiledData::TemplateObject::rawStringIndexAt(uint i) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV412CompiledData14TemplateObject16rawStringIndexAtEj(
    const QV4::CompiledData::TemplateObject *self,
    uint i) {
  return self->rawStringIndexAt(i);
}

//  QV4::CompiledData::TemplateObject::~TemplateObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData14TemplateObjectD1Ev(
    QV4::CompiledData::TemplateObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::TemplateObject::TemplateObject()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TemplateObject *ritual_ZN3QV412CompiledData14TemplateObjectC1Ev() {
  return new QV4::CompiledData::TemplateObject();
}

//  QV4::CompiledData::TemplateObject::TemplateObject(const
//      QV4::CompiledData::TemplateObject &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TemplateObject *ritual_ZN3QV412CompiledData14TemplateObjectC1ERKS1_(
    const QV4::CompiledData::TemplateObject *other) {
  return new QV4::CompiledData::TemplateObject(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::TemplateObject, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_TemplateObject() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::TemplateObject>());
}
