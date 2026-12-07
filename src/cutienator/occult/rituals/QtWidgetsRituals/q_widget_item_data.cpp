//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidgetitemdata_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidgetitemdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  QWidgetItemData::QWidgetItemData()
extern "C" Q_DECL_EXPORT
QWidgetItemData *ritual_ZN15QWidgetItemDataC1Ev() {
  return new QWidgetItemData();
}

//  QWidgetItemData::QWidgetItemData(int r, const QVariant &v)
extern "C" Q_DECL_EXPORT
QWidgetItemData *ritual_ZN15QWidgetItemDataC1EiRK8QVariant(
    int r,
    const QVariant *v) {
  return new QWidgetItemData(r, *v);
}

//  bool QWidgetItemData::operator==(const QWidgetItemData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QWidgetItemDataeqERKS_(
    const QWidgetItemData *self,
    const QWidgetItemData *other) {
  return self->operator==(*other);
}

//  QWidgetItemData::~QWidgetItemData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWidgetItemDataD1Ev(QWidgetItemData *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#include <QtCore/qlist.h>

//  QWidgetItemData::QWidgetItemData(const QWidgetItemData &other)
extern "C" Q_DECL_EXPORT
QWidgetItemData *ritual_ZN15QWidgetItemDataC1ERKS_(
    const QWidgetItemData *other) {
  return new QWidgetItemData(*other);
}

//  reads the data member int QWidgetItemData::role
extern "C" Q_DECL_EXPORT
int ritual_get_15QWidgetItemData4role(QWidgetItemData *self) {
  return self->role;
}

//  writes the data member int QWidgetItemData::role
extern "C" Q_DECL_EXPORT
void ritual_set_15QWidgetItemData4role(QWidgetItemData *self, int value) {
  self->role = value;
}

//  reads the data member QVariant QWidgetItemData::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_15QWidgetItemData5value(QWidgetItemData *self) {
  return &self->value;
}

//  writes the data member QVariant QWidgetItemData::value
extern "C" Q_DECL_EXPORT
void ritual_set_15QWidgetItemData5value(
    QWidgetItemData *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<QWidgetItemData>::QList()
extern "C" Q_DECL_EXPORT
QList<QWidgetItemData> *ritual_list_make_QWidgetItemData() {
  return new QList<QWidgetItemData>();
}

//  void QList<QWidgetItemData>::append(const QWidgetItemData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWidgetItemData(
    QList<QWidgetItemData> *self,
    const QWidgetItemData *element) {
  self->append(*element);
}

//  qsizetype QList<QWidgetItemData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWidgetItemData(
    const QList<QWidgetItemData> *self) {
  return self->size();
}

//  const QWidgetItemData &QList<QWidgetItemData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWidgetItemData *ritual_list_at_QWidgetItemData(
    const QList<QWidgetItemData> *self,
    long long index) {
  return new QWidgetItemData(self->at(index));
}

//  QList<QWidgetItemData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWidgetItemData(QList<QWidgetItemData> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(itemviews)

//  QList<QList<QWidgetItemData>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QWidgetItemData>> *ritual_list_make_QList_QWidgetItemData() {
  return new QList<QList<QWidgetItemData>>();
}

//  void QList<QList<QWidgetItemData>>::append(const QList<QWidgetItemData>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QWidgetItemData(
    QList<QList<QWidgetItemData>> *self,
    const QList<QWidgetItemData> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QWidgetItemData>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QWidgetItemData(
    const QList<QList<QWidgetItemData>> *self) {
  return self->size();
}

//  const QList<QWidgetItemData> &QList<QList<QWidgetItemData>>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QList<QWidgetItemData> *ritual_list_at_QList_QWidgetItemData(
    const QList<QList<QWidgetItemData>> *self,
    long long index) {
  return new QList<QWidgetItemData>(self->at(index));
}

//  QList<QList<QWidgetItemData>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QWidgetItemData(
    QList<QList<QWidgetItemData>> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)

//  the QMetaType of QWidgetItemData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetItemData() {
  return new QMetaType(QMetaType::fromType<QWidgetItemData>());
}

//  the QMetaType of QList<QWidgetItemData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWidgetItemData() {
  return new QMetaType(QMetaType::fromType<QList<QWidgetItemData>>());
}

//  the QMetaSequence of QList<QWidgetItemData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWidgetItemData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWidgetItemData>>());
}

//  the QMetaType of QList<QList<QWidgetItemData>>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QWidgetItemData() {
  return new QMetaType(QMetaType::fromType<QList<QList<QWidgetItemData>>>());
}

//  the QMetaSequence of QList<QList<QWidgetItemData>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QWidgetItemData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QWidgetItemData>>>());
}

#endif  // QT_CONFIG(itemviews)
