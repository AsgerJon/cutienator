//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  quint32 QV4::CompiledData::Lookup::type() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData6Lookup4typeEv(
    const QV4::CompiledData::Lookup *self) {
  return self->type();
}

//  quint32 QV4::CompiledData::Lookup::nameIndex() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData6Lookup9nameIndexEv(
    const QV4::CompiledData::Lookup *self) {
  return self->nameIndex();
}

//  quint32 QV4::CompiledData::Lookup::mode() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData6Lookup4modeEv(
    const QV4::CompiledData::Lookup *self) {
  return self->mode();
}

//  QV4::CompiledData::Lookup::Lookup()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Lookup *ritual_ZN3QV412CompiledData6LookupC1Ev() {
  return new QV4::CompiledData::Lookup();
}

//  QV4::CompiledData::Lookup::Lookup(Type type, Mode mode, quint32
//      nameIndex)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Lookup *ritual_ZN3QV412CompiledData6LookupC1ENS1_4TypeENS1_4ModeEj(
    QV4::CompiledData::Lookup::Type type,
    QV4::CompiledData::Lookup::Mode mode,
    quint32 nameIndex) {
  return new QV4::CompiledData::Lookup(type, mode, nameIndex);
}

//  QV4::CompiledData::Lookup::~Lookup()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData6LookupD1Ev(
    QV4::CompiledData::Lookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::CompiledData::Lookup::Lookup(const QV4::CompiledData::Lookup &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Lookup *ritual_ZN3QV412CompiledData6LookupC1ERKS1_(
    const QV4::CompiledData::Lookup *other) {
  return new QV4::CompiledData::Lookup(*other);
}

//  QList<QV4::CompiledData::Lookup>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::CompiledData::Lookup> *ritual_list_make_QV4__CompiledData__Lookup() {
  return new QList<QV4::CompiledData::Lookup>();
}

//  void QList<QV4::CompiledData::Lookup>::append(const
//      QV4::CompiledData::Lookup &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__CompiledData__Lookup(
    QList<QV4::CompiledData::Lookup> *self,
    const QV4::CompiledData::Lookup *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::CompiledData::Lookup>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__CompiledData__Lookup(
    const QList<QV4::CompiledData::Lookup> *self) {
  return self->size();
}

//  const QV4::CompiledData::Lookup
//      &QList<QV4::CompiledData::Lookup>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Lookup *ritual_list_at_QV4__CompiledData__Lookup(
    const QList<QV4::CompiledData::Lookup> *self,
    long long index) {
  return new QV4::CompiledData::Lookup(self->at(index));
}

//  QList<QV4::CompiledData::Lookup>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__CompiledData__Lookup(
    QList<QV4::CompiledData::Lookup> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Lookup, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Lookup() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Lookup>());
}

//  the QMetaType of QList<QV4::CompiledData::Lookup>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__CompiledData__Lookup() {
  return new QMetaType(QMetaType::fromType<QList<QV4::CompiledData::Lookup>>());
}

//  the QMetaSequence of QList<QV4::CompiledData::Lookup>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__CompiledData__Lookup() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::CompiledData::Lookup>>());
}
