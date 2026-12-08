//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiSortData::~QSSGRhiSortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGRhiSortDataD1Ev(QSSGRhiSortData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGRhiSortData::QSSGRhiSortData()
extern "C" Q_DECL_EXPORT
QSSGRhiSortData *ritual_ZN15QSSGRhiSortDataC1Ev() {
  return new QSSGRhiSortData();
}

//  QSSGRhiSortData::QSSGRhiSortData(const QSSGRhiSortData &other)
extern "C" Q_DECL_EXPORT
QSSGRhiSortData *ritual_ZN15QSSGRhiSortDataC1ERKS_(
    const QSSGRhiSortData *other) {
  return new QSSGRhiSortData(*other);
}

//  reads the data member float QSSGRhiSortData::d
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRhiSortData1d(QSSGRhiSortData *self) {
  return self->d;
}

//  writes the data member float QSSGRhiSortData::d
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRhiSortData1d(QSSGRhiSortData *self, float value) {
  self->d = value;
}

//  reads the data member int QSSGRhiSortData::indexOrOffset
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRhiSortData13indexOrOffset(QSSGRhiSortData *self) {
  return self->indexOrOffset;
}

//  writes the data member int QSSGRhiSortData::indexOrOffset
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRhiSortData13indexOrOffset(
    QSSGRhiSortData *self,
    int value) {
  self->indexOrOffset = value;
}

//  QList<QSSGRhiSortData>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRhiSortData> *ritual_list_make_QSSGRhiSortData() {
  return new QList<QSSGRhiSortData>();
}

//  void QList<QSSGRhiSortData>::append(const QSSGRhiSortData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRhiSortData(
    QList<QSSGRhiSortData> *self,
    const QSSGRhiSortData *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRhiSortData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRhiSortData(
    const QList<QSSGRhiSortData> *self) {
  return self->size();
}

//  const QSSGRhiSortData &QList<QSSGRhiSortData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRhiSortData *ritual_list_at_QSSGRhiSortData(
    const QList<QSSGRhiSortData> *self,
    long long index) {
  return new QSSGRhiSortData(self->at(index));
}

//  QList<QSSGRhiSortData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRhiSortData(QList<QSSGRhiSortData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiSortData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiSortData() {
  return new QMetaType(QMetaType::fromType<QSSGRhiSortData>());
}

//  the QMetaType of QList<QSSGRhiSortData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRhiSortData() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRhiSortData>>());
}

//  the QMetaSequence of QList<QSSGRhiSortData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRhiSortData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRhiSortData>>());
}
