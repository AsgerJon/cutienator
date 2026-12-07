//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const quint32_le *QV4::CompiledData::Block::localsTable() const
extern "C" Q_DECL_EXPORT
const quint32_le *ritual_ZNK3QV412CompiledData5Block11localsTableEv(
    const QV4::CompiledData::Block *self) {
  return self->localsTable();
}

//  int QV4::CompiledData::Block::calculateSize(int nLocals)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData5Block13calculateSizeEi(int nLocals) {
  return QV4::CompiledData::Block::calculateSize(nLocals);
}

//  size_t QV4::CompiledData::Block::align(size_t a)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN3QV412CompiledData5Block5alignEm(size_t a) {
  return QV4::CompiledData::Block::align(a);
}

//  QV4::CompiledData::Block::~Block()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData5BlockD1Ev(QV4::CompiledData::Block *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Block::Block()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Block *ritual_ZN3QV412CompiledData5BlockC1Ev() {
  return new QV4::CompiledData::Block();
}

//  QV4::CompiledData::Block::Block(const QV4::CompiledData::Block &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Block *ritual_ZN3QV412CompiledData5BlockC1ERKS1_(
    const QV4::CompiledData::Block *other) {
  return new QV4::CompiledData::Block(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Block, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Block() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Block>());
}
