//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::TranslationData::~TranslationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData15TranslationDataD1Ev(
    QV4::CompiledData::TranslationData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::CompiledData::TranslationData::TranslationData()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TranslationData *ritual_ZN3QV412CompiledData15TranslationDataC1Ev() {
  return new QV4::CompiledData::TranslationData();
}

//  QV4::CompiledData::TranslationData::TranslationData(const
//      QV4::CompiledData::TranslationData &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TranslationData *ritual_ZN3QV412CompiledData15TranslationDataC1ERKS1_(
    const QV4::CompiledData::TranslationData *other) {
  return new QV4::CompiledData::TranslationData(*other);
}

//  QList<QV4::CompiledData::TranslationData>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::CompiledData::TranslationData> *ritual_list_make_QV4__CompiledData__TranslationData() {
  return new QList<QV4::CompiledData::TranslationData>();
}

//  void QList<QV4::CompiledData::TranslationData>::append(const
//      QV4::CompiledData::TranslationData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__CompiledData__TranslationData(
    QList<QV4::CompiledData::TranslationData> *self,
    const QV4::CompiledData::TranslationData *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::CompiledData::TranslationData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__CompiledData__TranslationData(
    const QList<QV4::CompiledData::TranslationData> *self) {
  return self->size();
}

//  const QV4::CompiledData::TranslationData
//      &QList<QV4::CompiledData::TranslationData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::TranslationData *ritual_list_at_QV4__CompiledData__TranslationData(
    const QList<QV4::CompiledData::TranslationData> *self,
    long long index) {
  return new QV4::CompiledData::TranslationData(self->at(index));
}

//  QList<QV4::CompiledData::TranslationData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__CompiledData__TranslationData(
    QList<QV4::CompiledData::TranslationData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::TranslationData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_TranslationData() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::TranslationData>());
}

//  the QMetaType of QList<QV4::CompiledData::TranslationData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__CompiledData__TranslationData() {
  return new QMetaType(QMetaType::fromType<QList<QV4::CompiledData::TranslationData>>());
}

//  the QMetaSequence of QList<QV4::CompiledData::TranslationData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__CompiledData__TranslationData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::CompiledData::TranslationData>>());
}
