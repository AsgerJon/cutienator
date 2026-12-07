//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsidebar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsidebar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qstring.h>

//  QUrlModel::WatchItem::WatchItem()
extern "C" Q_DECL_EXPORT
QUrlModel::WatchItem *ritual_ZN9QUrlModel9WatchItemC1Ev() {
  return new QUrlModel::WatchItem();
}

//  reads the data member QModelIndex QUrlModel::WatchItem::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_9QUrlModel9WatchItem5index(
    QUrlModel::WatchItem *self) {
  return &self->index;
}

//  writes the data member QModelIndex QUrlModel::WatchItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_9QUrlModel9WatchItem5index(
    QUrlModel::WatchItem *self,
    const QModelIndex *value) {
  self->index = *value;
}

//  reads the data member QString QUrlModel::WatchItem::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QUrlModel9WatchItem4path(QUrlModel::WatchItem *self) {
  return new QString(self->path);
}

//  writes the data member QString QUrlModel::WatchItem::path
extern "C" Q_DECL_EXPORT
void ritual_set_9QUrlModel9WatchItem4path(
    QUrlModel::WatchItem *self,
    const QString *value) {
  self->path = *value;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)

//  QList<QUrlModel::WatchItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QUrlModel::WatchItem> *ritual_list_make_QUrlModel__WatchItem() {
  return new QList<QUrlModel::WatchItem>();
}

//  void QList<QUrlModel::WatchItem>::append(const QUrlModel::WatchItem
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QUrlModel__WatchItem(
    QList<QUrlModel::WatchItem> *self,
    const QUrlModel::WatchItem *element) {
  self->append(*element);
}

//  qsizetype QList<QUrlModel::WatchItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QUrlModel__WatchItem(
    const QList<QUrlModel::WatchItem> *self) {
  return self->size();
}

//  const QUrlModel::WatchItem &QList<QUrlModel::WatchItem>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QUrlModel::WatchItem *ritual_list_at_QUrlModel__WatchItem(
    const QList<QUrlModel::WatchItem> *self,
    long long index) {
  return new QUrlModel::WatchItem(self->at(index));
}

//  QList<QUrlModel::WatchItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QUrlModel__WatchItem(
    QList<QUrlModel::WatchItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)

//  QUrlModel::WatchItem::~WatchItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlModel9WatchItemD1Ev(QUrlModel::WatchItem *self) {
  delete self;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)

//  the QMetaType of QUrlModel::WatchItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUrlModel_WatchItem() {
  return new QMetaType(QMetaType::fromType<QUrlModel::WatchItem>());
}

//  the QMetaType of QList<QUrlModel::WatchItem>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QUrlModel__WatchItem() {
  return new QMetaType(QMetaType::fromType<QList<QUrlModel::WatchItem>>());
}

//  the QMetaSequence of QList<QUrlModel::WatchItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QUrlModel__WatchItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QUrlModel::WatchItem>>());
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)
