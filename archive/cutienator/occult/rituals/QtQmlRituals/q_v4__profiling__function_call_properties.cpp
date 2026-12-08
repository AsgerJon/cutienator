//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4profiling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Profiling::FunctionCallProperties::~FunctionCallProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling22FunctionCallPropertiesD1Ev(
    QV4::Profiling::FunctionCallProperties *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))
#include <QtCore/qlist.h>

//  QV4::Profiling::FunctionCallProperties::FunctionCallProperties()
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionCallProperties *ritual_ZN3QV49Profiling22FunctionCallPropertiesC1Ev() {
  return new QV4::Profiling::FunctionCallProperties();
}

//  QV4::Profiling::FunctionCallProperties::FunctionCallProperties(const
//      QV4::Profiling::FunctionCallProperties &other)
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionCallProperties *ritual_ZN3QV49Profiling22FunctionCallPropertiesC1ERKS1_(
    const QV4::Profiling::FunctionCallProperties *other) {
  return new QV4::Profiling::FunctionCallProperties(*other);
}

//  reads the data member qint64
//      QV4::Profiling::FunctionCallProperties::start
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV49Profiling22FunctionCallProperties5start(
    QV4::Profiling::FunctionCallProperties *self) {
  return self->start;
}

//  writes the data member qint64
//      QV4::Profiling::FunctionCallProperties::start
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling22FunctionCallProperties5start(
    QV4::Profiling::FunctionCallProperties *self,
    qint64 value) {
  self->start = value;
}

//  reads the data member qint64 QV4::Profiling::FunctionCallProperties::end
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV49Profiling22FunctionCallProperties3end(
    QV4::Profiling::FunctionCallProperties *self) {
  return self->end;
}

//  writes the data member qint64 QV4::Profiling::FunctionCallProperties::end
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling22FunctionCallProperties3end(
    QV4::Profiling::FunctionCallProperties *self,
    qint64 value) {
  self->end = value;
}

//  reads the data member quintptr QV4::Profiling::FunctionCallProperties::id
extern "C" Q_DECL_EXPORT
quintptr ritual_get_3QV49Profiling22FunctionCallProperties2id(
    QV4::Profiling::FunctionCallProperties *self) {
  return self->id;
}

//  writes the data member quintptr
//      QV4::Profiling::FunctionCallProperties::id
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling22FunctionCallProperties2id(
    QV4::Profiling::FunctionCallProperties *self,
    quintptr value) {
  self->id = value;
}

//  QList<QV4::Profiling::FunctionCallProperties>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Profiling::FunctionCallProperties> *ritual_list_make_QV4__Profiling__FunctionCallProperties() {
  return new QList<QV4::Profiling::FunctionCallProperties>();
}

//  void QList<QV4::Profiling::FunctionCallProperties>::append(const
//      QV4::Profiling::FunctionCallProperties &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Profiling__FunctionCallProperties(
    QList<QV4::Profiling::FunctionCallProperties> *self,
    const QV4::Profiling::FunctionCallProperties *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Profiling::FunctionCallProperties>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Profiling__FunctionCallProperties(
    const QList<QV4::Profiling::FunctionCallProperties> *self) {
  return self->size();
}

//  const QV4::Profiling::FunctionCallProperties
//      &QList<QV4::Profiling::FunctionCallProperties>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionCallProperties *ritual_list_at_QV4__Profiling__FunctionCallProperties(
    const QList<QV4::Profiling::FunctionCallProperties> *self,
    long long index) {
  return new QV4::Profiling::FunctionCallProperties(self->at(index));
}

//  QList<QV4::Profiling::FunctionCallProperties>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Profiling__FunctionCallProperties(
    QList<QV4::Profiling::FunctionCallProperties> *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QV4::Profiling::FunctionCallProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Profiling_FunctionCallProperties() {
  return new QMetaType(QMetaType::fromType<QV4::Profiling::FunctionCallProperties>());
}

//  the QMetaType of QList<QV4::Profiling::FunctionCallProperties>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Profiling__FunctionCallProperties() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Profiling::FunctionCallProperties>>());
}

//  the QMetaSequence of QList<QV4::Profiling::FunctionCallProperties>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Profiling__FunctionCallProperties() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Profiling::FunctionCallProperties>>());
}

#endif  // !(!QT_CONFIG(qml_debug))
