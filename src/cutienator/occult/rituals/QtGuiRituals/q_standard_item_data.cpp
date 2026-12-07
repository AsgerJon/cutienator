//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstandarditemmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstandarditemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  QStandardItemData::QStandardItemData()
extern "C" Q_DECL_EXPORT
QStandardItemData *ritual_ZN17QStandardItemDataC1Ev() {
  return new QStandardItemData();
}

//  QStandardItemData::QStandardItemData(int r, const QVariant &v)
extern "C" Q_DECL_EXPORT
QStandardItemData *ritual_ZN17QStandardItemDataC1EiRK8QVariant(
    int r,
    const QVariant *v) {
  return new QStandardItemData(r, *v);
}

//  QStandardItemData::QStandardItemData(const std::pair<const int &, const
//      QVariant &> &p)
extern "C" Q_DECL_EXPORT
QStandardItemData *ritual_ZN17QStandardItemDataC1ERKSt4pairIRKiRK8QVariantE(
    const std::pair<const int &, const QVariant &> *p) {
  return new QStandardItemData(*p);
}

//  bool QStandardItemData::operator==(const QStandardItemData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QStandardItemDataeqERKS_(
    const QStandardItemData *self,
    const QStandardItemData *other) {
  return self->operator==(*other);
}

//  QStandardItemData::~QStandardItemData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QStandardItemDataD1Ev(QStandardItemData *self) {
  delete self;
}

#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(standarditemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#include <QtCore/qlist.h>

//  QStandardItemData::QStandardItemData(const QStandardItemData &other)
extern "C" Q_DECL_EXPORT
QStandardItemData *ritual_ZN17QStandardItemDataC1ERKS_(
    const QStandardItemData *other) {
  return new QStandardItemData(*other);
}

//  reads the data member int QStandardItemData::role
extern "C" Q_DECL_EXPORT
int ritual_get_17QStandardItemData4role(QStandardItemData *self) {
  return self->role;
}

//  writes the data member int QStandardItemData::role
extern "C" Q_DECL_EXPORT
void ritual_set_17QStandardItemData4role(
    QStandardItemData *self,
    int value) {
  self->role = value;
}

//  reads the data member QVariant QStandardItemData::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_17QStandardItemData5value(QStandardItemData *self) {
  return &self->value;
}

//  writes the data member QVariant QStandardItemData::value
extern "C" Q_DECL_EXPORT
void ritual_set_17QStandardItemData5value(
    QStandardItemData *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<QStandardItemData>::QList()
extern "C" Q_DECL_EXPORT
QList<QStandardItemData> *ritual_list_make_QStandardItemData() {
  return new QList<QStandardItemData>();
}

//  void QList<QStandardItemData>::append(const QStandardItemData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStandardItemData(
    QList<QStandardItemData> *self,
    const QStandardItemData *element) {
  self->append(*element);
}

//  qsizetype QList<QStandardItemData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStandardItemData(
    const QList<QStandardItemData> *self) {
  return self->size();
}

//  const QStandardItemData &QList<QStandardItemData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStandardItemData *ritual_list_at_QStandardItemData(
    const QList<QStandardItemData> *self,
    long long index) {
  return new QStandardItemData(self->at(index));
}

//  QList<QStandardItemData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStandardItemData(QList<QStandardItemData> *self) {
  delete self;
}

#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(standarditemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)

//  the QMetaType of QStandardItemData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStandardItemData() {
  return new QMetaType(QMetaType::fromType<QStandardItemData>());
}

//  the QMetaType of QList<QStandardItemData>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QStandardItemData() {
  return new QMetaType(QMetaType::fromType<QList<QStandardItemData>>());
}

//  the QMetaSequence of QList<QStandardItemData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QStandardItemData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QStandardItemData>>());
}

#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(standarditemmodel)
