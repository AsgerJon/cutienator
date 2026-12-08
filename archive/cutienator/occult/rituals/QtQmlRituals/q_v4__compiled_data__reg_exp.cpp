//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::RegExp::RegExp()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::RegExp *ritual_ZN3QV412CompiledData6RegExpC1Ev() {
  return new QV4::CompiledData::RegExp();
}

//  QV4::CompiledData::RegExp::RegExp(quint32 flags, quint32 stringIndex)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::RegExp *ritual_ZN3QV412CompiledData6RegExpC1Ejj(
    quint32 flags,
    quint32 stringIndex) {
  return new QV4::CompiledData::RegExp(flags, stringIndex);
}

//  quint32 QV4::CompiledData::RegExp::flags() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData6RegExp5flagsEv(
    const QV4::CompiledData::RegExp *self) {
  return self->flags();
}

//  quint32 QV4::CompiledData::RegExp::stringIndex() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV412CompiledData6RegExp11stringIndexEv(
    const QV4::CompiledData::RegExp *self) {
  return self->stringIndex();
}

//  QV4::CompiledData::RegExp::~RegExp()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData6RegExpD1Ev(
    QV4::CompiledData::RegExp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::CompiledData::RegExp::RegExp(const QV4::CompiledData::RegExp &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::RegExp *ritual_ZN3QV412CompiledData6RegExpC1ERKS1_(
    const QV4::CompiledData::RegExp *other) {
  return new QV4::CompiledData::RegExp(*other);
}

//  QList<QV4::CompiledData::RegExp>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::CompiledData::RegExp> *ritual_list_make_QV4__CompiledData__RegExp() {
  return new QList<QV4::CompiledData::RegExp>();
}

//  void QList<QV4::CompiledData::RegExp>::append(const
//      QV4::CompiledData::RegExp &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__CompiledData__RegExp(
    QList<QV4::CompiledData::RegExp> *self,
    const QV4::CompiledData::RegExp *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::CompiledData::RegExp>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__CompiledData__RegExp(
    const QList<QV4::CompiledData::RegExp> *self) {
  return self->size();
}

//  const QV4::CompiledData::RegExp
//      &QList<QV4::CompiledData::RegExp>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::RegExp *ritual_list_at_QV4__CompiledData__RegExp(
    const QList<QV4::CompiledData::RegExp> *self,
    long long index) {
  return new QV4::CompiledData::RegExp(self->at(index));
}

//  QList<QV4::CompiledData::RegExp>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__CompiledData__RegExp(
    QList<QV4::CompiledData::RegExp> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::RegExp, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_RegExp() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::RegExp>());
}

//  the QMetaType of QList<QV4::CompiledData::RegExp>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__CompiledData__RegExp() {
  return new QMetaType(QMetaType::fromType<QList<QV4::CompiledData::RegExp>>());
}

//  the QMetaSequence of QList<QV4::CompiledData::RegExp>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__CompiledData__RegExp() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::CompiledData::RegExp>>());
}
